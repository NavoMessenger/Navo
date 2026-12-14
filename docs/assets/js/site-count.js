// One view and at most one outbound download intent per page load.
// No redirects, persistent identifiers, cookies, query strings or referrers.
(() => {
  if (!["www.navo.im", "navo.im"].includes(location.hostname) ||
      navigator.doNotTrack === "1" || navigator.globalPrivacyControl || navigator.webdriver) return;

  const count = action => {
    const body = [document.documentElement.lang, document.body.dataset.section, action].join("|");
    fetch("https://jvqrqmbinwzdbxvyrvlz.supabase.co/functions/v1/site-count", {
      method: "POST", credentials: "omit", referrerPolicy: "no-referrer",
      keepalive: true, body
    }).catch(() => {});
  };
  let visible = false;
  const view = () => {
    if (!visible && document.visibilityState === "visible") {
      visible = true;
      count("view");
    }
  };
  document.addEventListener("visibilitychange", view);
  view();
  let clicked = false;
  function record(event) {
    if (clicked || !event.isTrusted || event.defaultPrevented || event.button > 1) return;
    const link = event.target.closest("a[data-action]");
    if (!link) return;
    clicked = true;
    count(link.dataset.action);
  }
  document.addEventListener("click", record);
  document.addEventListener("auxclick", record);
})();
