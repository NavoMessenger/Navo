import routes from '../../docs/_data/routes.json' with { type: 'json' };
import products from '../../docs/_data/product.json' with { type: 'json' };

// Only published site paths. Do not rewrite app links, API calls or other subdomains.
const pages = new Map();
for (const { root } of Object.values(products)) {
  for (const suffix of ['', 'download.html', ...Object.values(routes)]) {
    const path = root + suffix;
    pages.set(path, path);
    if (path.endsWith('/')) {
      pages.set(path + 'index.html', path);
      if (path !== '/') pages.set(path.slice(0, -1), path);
    }
  }
}
for (const path of ['/privacy.html', '/zh-CN/privacy.html', '/terms.html', '/build.html',
                    '/robots.txt', '/sitemap.xml']) pages.set(path, path);

export function destination(request) {
  if (!['GET', 'HEAD'].includes(request.method)) return null;
  const url = new URL(request.url);
  if (!['www.navo.im', 'navo.im'].includes(url.hostname)) return null;
  const path = pages.get(url.pathname);
  if (!path) return null;
  const target = 'https://www.navo.im' + path + url.search;
  return target === url.href ? null : target;
}

export default {
  fetch(request) {
    const target = destination(request);
    if (!target) return fetch(request);
    return new Response(null, { status: 301, headers: {
      Location: target, 'Cache-Control': 'public, max-age=600'
    } });
  }
};
