#!/usr/bin/env python3
"""
Пререндер страниц KITSU Esports.

index.html — единственный источник правды (шаблон + JS). Скрипт запускает его в
headless-Chromium для каждого маршрута и сохраняет готовый HTML:
  home -> index.html, about -> about.html, team -> team.html, ...
Vercel (cleanUrls) отдаёт их как /, /about, /team ...

Запуск (после ЛЮБОЙ правки текстов/JS в index.html):
    pip install playwright && playwright install chromium
    python3 scripts/prerender.py
"""
import json, re, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.kitsuesports.space"
ROUTES = ["home", "jersey", "about", "team", "matches", "news", "partners", "contacts", "presskit"]
NOINDEX = {"matches"}                       # заглушки без контента
CRUMB = {"jersey": "Форма", "about": "О клубе", "team": "Команда", "matches": "Матчи",
         "news": "Новости", "partners": "Партнёры", "contacts": "Контакты", "presskit": "Пресс-кит"}

def url_of(r): return SITE + ("/" if r == "home" else "/" + r)
def fname(r): return "index.html" if r == "home" else r + ".html"

src = (ROOT / "index.html").read_text(encoding="utf-8")

# --- нормализуем шаблон: пустые main/nav, без служебного __ROUTE__ ---
src = re.sub(r'<script>window\.__ROUTE__="[a-z]+"</script>\n?', "", src)
src = re.sub(r'(<main id="main">).*?(</main>)', r'\1\2', src, flags=re.S)
src = re.sub(r'(<nav id="nav"[^>]*>).*?(</nav>)', r'\1\2', src, count=1, flags=re.S)
template = src

def set_meta(html, name_attr, key, value):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (name_attr, re.escape(key)))
    return pat.sub(lambda m: m.group(1) + value.replace('"', "&quot;") + m.group(2), html)

with sync_playwright() as p:
    b = p.chromium.launch()
    for r in ROUTES:
        ctx = b.new_context(locale="ru-RU", viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())
        pg.set_content(template.replace("<script>\nconst P=", '<script>window.__ROUTE__="%s"</script>\n<script>\nconst P=' % r, 1), wait_until="load")
        pg.wait_for_selector("#main > *", timeout=5000)
        d = pg.evaluate("""() => ({
            title: document.title,
            desc: document.querySelector('meta[name="description"]').content,
            main: document.getElementById('main').innerHTML,
            nav: document.getElementById('nav').innerHTML })""")
        ctx.close()
        main = re.sub(r'\s*video-ready', "", d["main"])
        html = template
        html = re.sub(r'(<main id="main">)(</main>)', lambda m: m.group(1) + main + m.group(2), html, count=1)
        html = re.sub(r'(<nav id="nav"[^>]*>)(</nav>)', lambda m: m.group(1) + d["nav"] + m.group(2), html, count=1)
        # head
        t = d["title"].replace("&", "&amp;")
        html = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % t, html, count=1, flags=re.S)
        html = set_meta(html, "name", "description", d["desc"])
        for k in ("og:title", "og:description"):
            html = set_meta(html, "property", k, d["title"] if k == "og:title" else d["desc"])
        html = set_meta(html, "name", "twitter:title", d["title"])
        html = set_meta(html, "name", "twitter:description", d["desc"])
        html = set_meta(html, "property", "og:url", url_of(r))
        html = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url_of(r) + m.group(2), html, count=1)
        robots = "noindex, follow" if r in NOINDEX else "index, follow, max-image-preview:large"
        html = set_meta(html, "name", "robots", robots)
        # JSON-LD
        m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, re.S)
        ld = json.loads(m.group(1))
        ld["@graph"] = [n for n in ld["@graph"] if n.get("@type") not in ("WebPage", "BreadcrumbList", "AboutPage", "CollectionPage")]
        if r != "home":
            ld["@graph"].append({"@type": "AboutPage" if r == "about" else "WebPage",
                "@id": url_of(r) + "#webpage", "url": url_of(r), "name": d["title"], "description": d["desc"],
                "inLanguage": "ru", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#organization"}})
            ld["@graph"].append({"@type": "BreadcrumbList", "@id": url_of(r) + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "KITSU Esports", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": CRUMB[r], "item": url_of(r)}]})
        html = html.replace(m.group(0), '<script type="application/ld+json">\n%s\n</script>' % json.dumps(ld, ensure_ascii=False, indent=2), 1)
        # маршрут для JS
        html = html.replace("<script>\nconst P=", '<script>window.__ROUTE__="%s"</script>\n<script>\nconst P=' % r, 1)
        (ROOT / fname(r)).write_text(html, encoding="utf-8")
        print("OK", fname(r).ljust(14), url_of(r), "| noindex" if r in NOINDEX else "")
    b.close()
