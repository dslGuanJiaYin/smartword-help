// 仅由通用入口加载，按浏览器语言偏好跳转。固定语言页面和禁用脚本的访问保留静态正文。
(() => {
  const script = document.currentScript;
  const supported = ["zh-hans", "en", "ja", "fr", "es", "pt", "ar", "ko", "ru"];
  // 地区变体与同语种译文关联，如 pt-BR 对应 pt。无匹配时继续显示简体中文。
  const preferences = navigator.languages?.length ? navigator.languages : [navigator.language];
  const preferred = preferences
    .map((language) => language.toLowerCase().split("-")[0])
    .map((language) => language === "zh" ? "zh-hans" : language)
    .find((language) => supported.includes(language));

  if (preferred && preferred !== "zh-hans") {
    const destination = new URL(`${script.dataset.destination}${preferred}/${script.dataset.page}/`, location.href);
    location.replace(destination);
  }
})();
