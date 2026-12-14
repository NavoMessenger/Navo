// Releases can omit platforms. Keep the static, verified links when offline,
// rate limited, or when the recent releases contain no compatible package.
(function () {
  const links = document.querySelectorAll("[data-release-platform]");
  if (!links.length) return;

  const formats = {
    android: /-arm64-v8a-release\.apk$/i,
    windows: /-windows-setup\.exe$/i,
    portable: /-windows\.zip$/i,
    macos: /-macos-arm64\.dmg$/i
  };
  const prefix = "https://github.com/NavoMessenger/Navo/releases/download/";
  fetch("https://api.github.com/repos/NavoMessenger/Navo/releases?per_page=15")
    .then(response => response.ok ? response.json() : [])
    .then(releases => {
      const assets = releases
        .filter(r => !r.draft && !r.prerelease)
        .sort((a, b) => Date.parse(b.published_at) - Date.parse(a.published_at))
        .flatMap(r => r.assets)
        .filter(a => a.state === "uploaded" && a.browser_download_url.startsWith(prefix)
          && !/unsigned|adhoc|debug|arm64.*windows|windows.*arm64/i.test(a.name));
      links.forEach(link => {
        const format = formats[link.dataset.releasePlatform];
        const match = assets.find(a => format && format.test(a.name));
        if (match) {
          link.href = match.browser_download_url;
          link.title = match.name;
          const label = document.querySelector('[data-filename="' + link.dataset.releasePlatform + '"]');
          if (label) label.textContent = match.name;
        }
      });
    })
    .catch(() => {});
})();
