import { readFileSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import worker, {destination} from './index.mjs';

const sitemap = readFileSync(process.argv[2], 'utf8');
const urls = Array.from(sitemap.matchAll(/<loc>([^<]+)<\/loc>/g), m => m[1]);
const data = name => JSON.parse(readFileSync(new URL('../../docs/_data/' + name + '.json', import.meta.url), 'utf8'));
const expected = Object.keys(data('product')).length * (Object.keys(data('routes')).length + 2) + 4;
assert.equal(urls.length, expected);
assert.equal(new Set(urls).size, expected);
let count = 0;
for (const url of urls) {
  const path = new URL(url).pathname;
  for (const origin of ['http://navo.im', 'http://www.navo.im', 'https://navo.im', 'https://www.navo.im']) {
    const variants = [path];
    if (path.endsWith('/')) variants.push(path+'index.html', path.slice(0, -1));
    for (const suffix of variants) {
      const query = '?platform=ios&text=a%2Bb';
      const request = new Request(origin+suffix+query);
      const target = url+query;
      if (request.url === target) assert.equal(destination(request), null);
      else {
        const response = await worker.fetch(request);
        assert.equal(response.status, 301);
        assert.equal(response.headers.get('location'), target);
        assert.equal(destination(new Request(target)), null);
      }
      count++;
    }
  }
}
for (const url of ['https://tg.navo.im/guides', 'https://navo.im/pass.html?claim=example',
  'https://www.navo.im/pass.html', 'https://www.navo.im/guides/missing',
  'http://navo.im/.well-known/assetlinks.json','https://www.navo.im/assets/js/product.js'])
  assert.equal(destination(new Request(url)),null);
assert.equal(destination(new Request('http://www.navo.im/guides',{method:'POST'})),null);
assert.equal(destination(new Request('http://navo.im/zh-CN',{method:'HEAD'})),'https://www.navo.im/zh-CN/');
console.log(count, 'variants checked plus exclusions');
