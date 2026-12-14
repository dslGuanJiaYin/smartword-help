"""将九语文案与共享样式生成为 GitHub Pages 可直接托管的静态页面。"""

import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "dist"
DEFAULT = "zh-hans"
PAGES = ("privacy", "support")
EMAIL = "zmuyi2026@163.com"
OPERATOR = "黄朱华"
UPDATED_ISO = "2026-12-14"
GITHUB_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
LOCALES = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
EMAIL_LINK = f'<a href="mailto:{EMAIL}"><bdi dir="ltr">{EMAIL}</bdi></a>'


def render_page(locale, page, depth, automatic=False):
    """返回指定语言及主题的完整 HTML。

    depth 是页面目录相对部署根目录的层级，用来生成可在仓库子路径下工作的链接。
    automatic 仅用于通用入口，允许按浏览器首选语言跳转。固定语言入口始终保留译文。
    本地化字符串先转义，正文仅支持已定义的邮箱和托管服务说明链接。
    """
    content = LOCALES[locale]
    document = content[page]
    base = "../" * depth or "./"
    direction = "rtl" if locale == "ar" else "ltr"

    # 站点导航保持当前语言，语言项联到同一主题的固定地址。
    navigation = "\n".join(
        f'<a href="{base}{locale}/{name}/"'
        + (' aria-current="page"' if name == page else '')
        + f'>{escape(content[name]["title"])}</a>'
        for name in PAGES
    )
    languages = "\n".join(
        f'<li><a href="{base}{code}/{page}/" hreflang="{item["tag"]}" '
        f'lang="{item["tag"]}" dir="auto"'
        + (' aria-current="true"' if code == locale else '')
        + f'>{escape(item["language"])}</a></li>'
        for code, item in LOCALES.items()
    )
    alternate = "\n".join(
        f'<link rel="alternate" hreflang="{item["tag"]}" href="{base}{code}/{page}/">'
        for code, item in LOCALES.items()
    )
    alternate += f'\n<link rel="alternate" hreflang="x-default" href="{base}{page}/">'
    github_link = f'<a href="{GITHUB_PRIVACY}">{escape(content["github"])}</a>'
    sections = "\n".join(
        '<section class="document-section">'
        f'<h2>{escape(heading)}</h2>'
        f'<p>{escape(body).format(email=EMAIL_LINK, github=github_link)}</p>'
        '</section>'
        for heading, body in document["sections"]
    )
    updated = (
        f'<time datetime="{UPDATED_ISO}">{escape(content["updated"])}</time>'
        if page == "privacy" else ""
    )
    language_script = (
        f'<script src="{base}assets/language.js" data-destination="{base}" data-page="{page}"></script>'
        if automatic else ""
    )

    # 页面由站点标识、导航、语言菜单、正文和运营者联系信息组成，邮件链接由系统处理。
    return f"""<!doctype html>
<!-- 本页由 build.py 生成。页面文案在 content.json 中维护，样式在 assets 中共享。 -->
<html lang="{content["tag"]}" dir="{direction}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(document["intro"])}">
  <title>{escape(document["title"])} · {escape(content["app"])}</title>
  <link rel="icon" href="{base}assets/app-icon.png" type="image/png">
  <link rel="stylesheet" href="{base}assets/style.css">
  {alternate}
  {language_script}
</head>
<body>
  <a class="skip" href="#content">{escape(content["skip"])}</a>
  <header class="site-header">
    <div class="header-inner">
      <div class="brand">
        <img src="{base}assets/app-icon.png" alt="" width="42" height="42">
        <span>{escape(content["app"])}</span>
      </div>
      <nav class="primary-nav" aria-label="{escape(content["nav"])}">
        {navigation}
      </nav>
      <details class="language-picker">
        <summary aria-label="{escape(content["languageLabel"])} · {escape(content["language"])}">
          <span lang="{content["tag"]}">{escape(content["language"])}</span>
        </summary>
        <ul>{languages}</ul>
      </details>
    </div>
  </header>
  <main id="content" class="layout" tabindex="-1">
    <div class="document-heading">
      <h1>{escape(document["title"])}</h1>
      <p>{escape(document["intro"])}</p>
      {updated}
    </div>
    <dl class="contact">
      <dt>{escape(content["operator"])}</dt>
      <dd><bdi lang="zh-Hans">{OPERATOR}</bdi></dd>
      <dt>{escape(content["contact"])}</dt>
      <dd>{EMAIL_LINK}</dd>
    </dl>
    <article class="document-body" aria-label="{escape(document["title"])}">
      {sections}
    </article>
  </main>
</body>
</html>
"""


def build():
    """重建 dist 目录并写入十八个固定页面和三个通用入口。

    只清理网站目录下的构建输出。任何文案缺失或写入失败均使构建失败，供发布任务检查。
    """
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "assets", OUTPUT / "assets")
    (OUTPUT / ".nojekyll").touch()
    entries = [(Path("."), DEFAULT, "privacy", True)]
    entries.extend((Path(page), DEFAULT, page, True) for page in PAGES)
    entries.extend(
        (Path(locale, page), locale, page, False)
        for locale in LOCALES
        for page in PAGES
    )
    for path, locale, page, automatic in entries:
        destination = OUTPUT / path
        destination.mkdir(exist_ok=True, parents=True)
        html = render_page(locale, page, len(path.parts), automatic)
        (destination / "index.html").write_text(html, encoding="utf-8")
    print(f"已生成 {len(entries)} 个页面：{OUTPUT}")


if __name__ == "__main__":
    build()
