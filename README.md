# 汉字学习 · 隐私政策与技术支持

站点提供简体中文、英语、日语、法语、西班牙语、葡萄牙语、阿拉伯语、韩语和俄语。两类页面各有九个固定网址，正文和语言切换可在禁用 JavaScript 时使用。站点首页和两个通用入口根据浏览器的语言偏好显示对应版本，无法匹配时显示简体中文。

## 本地预览

在本目录运行以下命令，然后打开 [本地预览](http://localhost:8000/)。

```sh
python3 build.py
python3 -m http.server 8000 --directory dist
```

使用 Python 3.8 或更新版本。九语文案在 `content.json`，邮箱、运营者和更新日期对应的机器可读值在 `build.py`。修改日期时也要更新各语言的日期文字。页面样式、应用图标和通用入口的语言脚本在 `assets/`。

## 发布到 GitHub Pages

1. 创建一个独立的公开 GitHub 仓库，例如 `smartword-help`。将本目录的内容放在该仓库的 `main` 分支根目录，包括隐藏的 `.github/` 和 `.gitignore`。
2. 在仓库的 **Settings → Pages → Build and deployment → Source** 中选择 **Deploy from a branch**，分支选择 `main`，目录选择 `/ (root)`，然后保存。
3. GitHub Pages 会直接发布 `main` 根目录中已生成的静态页面。更新文案或样式后，先在本地运行 `python3 build.py`，再提交生成的 `dist` 内容到仓库根目录。
4. 部署成功后，从 Pages 设置页复制站点网址。站点网址通常为 `https://<账号>.github.io/<仓库名>/`。下表中的路径与该网址拼接后可用于 App Store Connect。通用入口为 `privacy/` 和 `support/`。

| 语言 | Privacy Policy URL 路径 | Support URL 路径 |
| --- | --- | --- |
| 简体中文 | `zh-hans/privacy/` | `zh-hans/support/` |
| 英语 | `en/privacy/` | `en/support/` |
| 日语 | `ja/privacy/` | `ja/support/` |
| 法语 | `fr/privacy/` | `fr/support/` |
| 西班牙语 | `es/privacy/` | `es/support/` |
| 葡萄牙语 | `pt/privacy/` | `pt/support/` |
| 阿拉伯语 | `ar/privacy/` | `ar/support/` |
| 韩语 | `ko/privacy/` | `ko/support/` |
| 俄语 | `ru/privacy/` | `ru/support/` |

[GitHub Pages 发布设置](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [App Store Connect 隐私政策网址](https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy/) · [App Store Connect 技术支持网址](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/)
