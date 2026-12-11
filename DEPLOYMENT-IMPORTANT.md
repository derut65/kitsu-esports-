# KITSU Esports — важные настройки публикации

## Что исправлено в этой версии
- Удалены дубли старых профилей игроков из корня репозитория. Единственные актуальные HTML-профили находятся в `players/`.
- Исправлена незакрытая кавычка/тег в HTML-шаблоне страницы формы: изображение editorial campaign теперь корректно закрывается перед блоком подписи.
- На главной добавлено статичное изображение формы как fallback под видео. Если браузер не воспроизводит видео, форма всё равно отображается.
- Убрано автоматическое перенаправление `www` → apex из `vercel.json`, так как оно могло конфликтовать с перенаправлением, настроенным в Vercel или Cloudflare, и вызывать `ERR_TOO_MANY_REDIRECTS`.
- Добавлены адресные перенаправления старых URL `/hayson`, `/tw1ntle` и т. д. на канонические `/players/<ник>`.

## Правильная структура
- `index.html` — главная страница
- `players/` — шесть актуальных профилей
- `assets/` — изображения и видео
- `vercel.json` — настройки статического деплоя
- `robots.txt` и `sitemap.xml` — индексация

## Домен: основной адрес — www
Сайт работает на `https://www.kitsuesports.space`, а `kitsuesports.space` перенаправляется на него (проверено на живом сайте). Все canonical, Open Graph, JSON-LD, `sitemap.xml` и `robots.txt` указывают на `www`.

1. Vercel → проект → Settings → Domains: Primary Domain — `www.kitsuesports.space`, у `kitsuesports.space` включён redirect на него.
2. Обратное правило (`www` → без `www`) нигде не включай: в Vercel, Cloudflare и `vercel.json` — иначе будет `ERR_TOO_MANY_REDIRECTS`.
3. В Google Search Console используй ресурс «Домен» (`kitsuesports.space`): он покрывает оба адреса.

## После загрузки на GitHub
Загружай содержимое архива в корень репозитория с сохранением `assets/` и `players/`. Не переноси HTML-профили из `players/` в корень.

Проверь после завершения нового деплоя:
- `https://www.kitsuesports.space/`
- `https://www.kitsuesports.space/players/hayson`
- `https://www.kitsuesports.space/players/tw1ntle`
- `https://www.kitsuesports.space/assets/embedded-04-eeb1dbc29fc6.webp`

Если после этого остаётся `ERR_TOO_MANY_REDIRECTS`, причина уже в настройке доменов/прокси вне `vercel.json`: проверь redirect rules в Vercel и Cloudflare.

## Маршруты и пререндер (обновлено 11.12.2026)
- Раздел сайта = отдельный URL: `/`, `/about`, `/team`, `/jersey`, `/news`, `/contacts`, `/presskit`, `/partners`, `/matches` (noindex, пока заглушка). Hash-ссылки `/#about` автоматически перенаправляются.
- Каждая страница — готовый HTML (`index.html`, `about.html`, `team.html` …), созданный скриптом `scripts/prerender.py` из шаблона `index.html`.
- **После любой правки текстов или JS в `index.html` запускай:** `pip install playwright && playwright install chromium && python3 scripts/prerender.py`, затем коммить все `*.html` в корне.
- Когда на `/matches` появится реальный контент: убери `matches` из `NOINDEX` в `scripts/prerender.py`, добавь `/matches` в `sitemap.xml`.
- Папка `scripts/` и `*.md` не деплоятся (`.vercelignore`).
- Дубли (`hayson (4).html`, `embedded-*` в корне и т. п.) удалены. При заливке на GitHub удали эти файлы в репозитории вручную — загрузка архива сама ничего не удаляет.
