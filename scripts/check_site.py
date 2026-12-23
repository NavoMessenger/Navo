"""Check the production Jekyll build with Python 3 and beautifulsoup4.

Usage: python3 scripts/check_site.py /path/to/_site
"""
import json
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup


ORIGIN = "https://www.navo.im"
LANGS = ("en", "zh-CN", "ru", "es", "pt-BR", "ar", "fa", "tr", "id", "ja")
PLATFORMS = {"android", "ios", "windows", "macos"}
ROOTS = {lang: "/" if lang == "en" else f"/{lang}/" for lang in LANGS}


def read_html(site, path):
    file = site / path.lstrip("/")
    if path.endswith("/"):
        file /= "index.html"
    return BeautifulSoup(file.read_text(encoding="utf-8"), "html.parser")


def verify(site, routes):
    sitemap = ElementTree.parse(site / "sitemap.xml")
    urls = [item.text for item in sitemap.findall(".//{*}loc")]
    assert len(urls) == len(routes) * len(LANGS) + 4
    assert len(urls) == len(set(urls)), "Duplicate sitemap URL"
    assert ORIGIN + "/pass.html" not in urls
    assert "noindex" in read_html(site, "/pass.html").select_one('meta[name="robots"]')["content"]
    assert ORIGIN + "/sitemap.xml" in (site / "robots.txt").read_text()
    articles = {slug for slug in routes.values() if slug.startswith("guides/") and slug != "guides/"}
    assert len(articles) == 35
    task_guides = {"translate", "logout", "twostep", "timer"}
    scenarios = task_guides | {"devices", "phone", "applock", "poll", "invite", "filter"}
    versioned = scenarios | {"call", "screen", "export", "mini", "privacy", "share"}
    workflows = versioned | {"qr", "login", "notify", "cache", "media", "search", "saved", "schedule"}
    assert {routes[k] for k in workflows} <= articles
    related_guides = set()
    for lang, root in ROOTS.items():
        catalog = read_html(site, root + routes["guides"])
        jumps = [a["href"] for a in catalog.select(".guide-jumps a")]
        assert jumps == ["#" + h["id"] for h in catalog.select("[data-group] h2")], lang
        support = read_html(site, root + routes["support"])
        help_urls = {a["href"] for a in support.select(".related a")}
        assert all(root + routes[k] in help_urls for k in ("login", "qr", "notify", "media", "cache")), lang
    titles, descriptions, inbound, expected = set(), set(), set(), set()
    links = 0
    for view, suffix in routes.items():
        paths = {lang: root + suffix for lang, root in ROOTS.items()}
        targets = {lang: ORIGIN + path for lang, path in paths.items()}
        for lang, path in paths.items():
            root, url = ROOTS[lang], targets[lang]
            doc = read_html(site, path)
            expected.add(url)
            assert url in urls and doc.html["lang"] == lang, path
            assert (doc.html.get("dir") == "rtl") == (lang in ("ar", "fa")), path
            assert doc.body["data-section"] == view, path
            assert len(doc.select("h1")) == 1 and doc.h1.get_text(strip=True), path
            assert not doc.select('meta[name="robots"][content*="noindex"]'), path
            assert [n["href"] for n in doc.select('link[rel="canonical"]')] == [url], path
            alts = doc.select("link[hreflang]")
            assert len(alts) == len(LANGS) + 1, path
            assert {n["hreflang"]: n["href"] for n in alts} == dict(targets, **{"x-default": targets["en"]}), path
            assert {a["lang"]: a["href"] for a in doc.select(".language-grid a")} == paths, path
            title = doc.title.get_text(strip=True)
            desc = doc.select_one('meta[name="description"]')["content"]
            assert title and desc, path
            assert doc.select_one('meta[property="og:url"]')["content"] == url, path
            assert doc.select_one('meta[property="og:locale"]')["content"].startswith(lang.split("-")[0]), path
            for name, value in (("title", title), ("description", desc)):
                assert doc.select_one(f'meta[property="og:{name}"]')["content"] == value, path
                assert doc.select_one(f'meta[name="twitter:{name}"]')["content"] == value, path
            ids = [n["id"] for n in doc.select("[id]")]
            assert len(ids) == len(set(ids)), (path, [i for i in ids if ids.count(i) > 1])
            for node in doc.select("a[href], use[href], img[src], script[src], link[rel=stylesheet]"):
                ref = node.get("href", node.get("src"))
                assert ref and ref.strip(), (path, node)
                target = urlsplit(urljoin(url, ref))
                if target.netloc != "www.navo.im":
                    continue
                dest = site / unquote(target.path).lstrip("/")
                if target.path.endswith("/"):
                    dest /= "index.html"
                assert dest.is_file(), (path, ref)
                if target.path == path and target.fragment:
                    assert target.fragment in ids, (path, ref)
                if node.name == "a" and target.path != path and not node.has_attr("hreflang"):
                    inbound.add(ORIGIN + target.path)
                links += 1
            schema = [json.loads(n.string) for n in doc.select('script[type="application/ld+json"]')]
            assert schema[0]["inLanguage"] == lang, path
            assert title not in titles and desc not in descriptions, path
            titles.add(title)
            descriptions.add(desc)
            entity = schema[0]
            assert entity["url"] == url and entity["description"] == desc, path
            if view in PLATFORMS or view in ("index", "download"):
                assert entity["@type"] == "WebPage" and entity["name"] == title, path
                assert entity["about"]["@type"] == "SoftwareApplication", path
                assert entity["about"]["downloadUrl"] == ORIGIN + root + "download.html", path
                assert doc.select_one(".release-info"), path
                if view in PLATFORMS:
                    guide = "desktop" if view in {"windows", "macos"} else "accounts"
                    assert doc.select_one(f'.chapter a[href="{root + routes[guide]}"]'), path
                if view in {"index", "download"}:
                    for guide in ("accounts", "desktop"):
                        assert doc.select_one(f'main a[href="{root + routes[guide]}"]'), path
                if view == "download":
                    assert doc.select_one(".home-platforms header p").get_text(strip=True) == desc, path
                continue
            assert entity["name"] == doc.h1.get_text(strip=True), path
            if view == "guides":
                assert entity["@type"] == "CollectionPage", path
                assert {item["url"] for item in entity["hasPart"]} == {ORIGIN + root + s for s in articles}, path
                assert {a["href"] for a in doc.select(".catalog a")} == {
                    root + slug for key, slug in routes.items() if key not in ("guides", "index", "download")
                }, path
            elif view == "support":
                assert entity["@type"] == "ContactPage", path
                assert len(doc.select(".support-checklist li")) == 4, path
                assert doc.select_one('a[href="mailto:support@navo.im"]'), path
            else:
                assert entity["@type"] == "TechArticle" and entity["headline"] == entity["name"], path
                assert entity["datePublished"] <= entity["dateModified"], path
                references = {a["href"] for a in doc.select(".sources a")}
                assert entity["citation"] in references, path
                assert any("/Navo-Client/blob/" in ref for ref in references), path
                if lang == "fa" and view in ("translation", "fix"):
                    assert doc.select_one(".conversation > p[lang=zh-CN]"), path
                    assert doc.select_one(".conversation details p[lang=en]"), path
                if view == "accounts":
                    image = doc.select_one(".platform-view img")["src"]
                    assert "/mobile/" in image and entity["image"] == ORIGIN + image, path
                    assert doc.select_one('meta[property="og:image"]')["content"] == entity["image"], path
                    assert doc.select_one(".field-check").get_text(strip=True), path
                if view == "desktop":
                    frames = [ORIGIN + img["src"] for img in doc.select(".switch-frames img")]
                    assert len(frames) == 2 and entity["image"] == frames, path
                if view == "share":
                    assert ORIGIN + doc.select_one(".share-preview img")["src"] == entity["image"], path
                if view == "export":
                    assert "4.3.3" in desc and "attachments/42/route.pdf" in doc.select_one("#example").text, path
                if view == "badge":
                    assert "4.3.3" in desc and "4.3.4" in doc.select_one(".instructions").text, path
                if view in ("media", "export") and lang in ("ru", "ar", "fa", "tr", "id", "pt-BR"):
                    label = "Auto-download media" if view == "media" else "Export chat history"
                    assert label in doc.select_one("article").text, path
                if view == "summaries":
                    assert len(doc.select(".sequence dd")) == 3, path
                if view in ("call", "screen"):
                    assert len(doc.select(".platform-matrix tbody tr")) == 3, path
                assert entity["articleSection"] in [n.get_text(strip=True) for n in doc.select(".chapters strong")], path
                related_guides.update(a["href"] for a in doc.select(".related a"))
                if view in {"accounts", "desktop"}:
                    other, context = ("desktop", "folders") if view == "accounts" else ("accounts", "logout")
                    assert doc.select_one(f'.related a[href="{root + routes[other]}"]'), path
                    assert doc.select_one(f'.chapter p a[href="{root + routes[context]}"]'), path
                    assert doc.select_one("article header p").get_text(strip=True) == desc, path
                if view in scenarios | {"accounts", "desktop"}:
                    assert doc.select_one("#example details summary").get_text(strip=True), path
                    assert doc.select_one("#example details p").get_text(strip=True), path
                    assert entity["headline"] == doc.h1.get_text(strip=True), path
                if view in versioned:
                    if view not in task_guides:
                        assert "4.3.4" in desc, path
                    else:
                        assert doc.select_one(".field-check").get_text(strip=True), path
                        assert doc.select_one(".guide-version").get_text(strip=True) != "Navo 4.3.4", path
                        if view == "timer":
                            assert [n.text for n in doc.select("#example dt")] == ["08:55", "09:00", "09:10"], path
                            assert len(doc.select("#example dd")) == 3, path
                        if view == "translate":
                            source = doc.select_one("#example > p[dir=auto]")
                            assert source["lang"] == {"en": "es", "fa": "fa"}.get(lang, "en"), path
                    assert doc.select_one(".guide-version bdi").text == "Navo 4.3.4", path
                    assert doc.select_one("article header p").get_text(strip=True) == desc, path
                    if view in {"privacy", "share"}:
                        assert doc.select_one('.chapter-tip a[href$="/privacy.html"]'), path
                if view in workflows:
                    assert entity["datePublished"] <= entity["dateModified"], path
                    assert doc.select_one("#example p").get_text(strip=True), path
                    if view in workflows - {"media", "search", "export", "privacy", "share", "filter"}:
                        assert entity["citation"] == doc.select_one(".sources a")["href"], path
                assert entity["dateModified"].startswith(doc.time["datetime"]), path
                assert schema[1]["@type"] == "BreadcrumbList", path
                assert [i["item"] for i in schema[1]["itemListElement"]] == [
                    ORIGIN + root, ORIGIN + root + "guides/", url
                ], path
                assert len(doc.select(".instructions li")) >= 3 and doc.select_one(".chapter-tip h2"), path
                localized = {root + s for s in articles}
                sidebar = [a["href"] for a in doc.select(".chapters a") if a["href"] in localized]
                assert len(sidebar) == len(articles) and len(set(sidebar)) == len(sidebar), path
                position = sidebar.index(path)
                turns = sidebar[max(0, position-1):position] + (sidebar[position+1:position+2] or [root + "guides/"])
                assert [a["href"] for a in doc.select(".turn-page a")] == turns, path
                assert len(doc.select(".related a")) >= 3, path
                assert doc.select_one(".chapters a[aria-current]")["href"] == path, path
                for a in doc.select(".related a, .turn-page a, .chapters a"):
                    assert a["href"].startswith(root) and a.get_text(strip=True), path
    for root in ROOTS.values():
        for key in scenarios:
            assert root + routes[key] in related_guides, (root, key)
    assert set(urls) - expected == {ORIGIN + p for p in (
        "/privacy.html", "/zh-CN/privacy.html", "/terms.html", "/build.html"
    )}
    assert expected.issubset(inbound), expected - inbound
    print(f"{len(urls)} sitemap URLs, {len(expected)} localized pages, "
          f"{len(LANGS)*len(articles)} guides, {links} local links and assets checked.")


if __name__ == "__main__":
    routes_file = Path(__file__).resolve().parents[1] / "docs/_data/routes.json"
    verify(Path(sys.argv[1]), dict(json.loads(routes_file.read_text()), index="", download="download.html"))
