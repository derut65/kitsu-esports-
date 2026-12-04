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

## ОБЯЗАТЕЛЬНО: проверить домены Vercel
Основной домен: `https://kitsuesports.space`.

1. Открой Vercel → нужный проект → Settings → Domains.
2. Установи `kitsuesports.space` как Primary Domain.
3. Если `www.kitsuesports.space` подключён, настрой только один редирект `www` → `kitsuesports.space`.
4. Удали обратное правило `kitsuesports.space` → `www.kitsuesports.space` в Vercel, Cloudflare или другом CDN/DNS-провайдере.
5. Не добавляй host-redirect обратно в `vercel.json`.

## После загрузки на GitHub
Загружай содержимое архива в корень репозитория с сохранением `assets/` и `players/`. Не переноси HTML-профили из `players/` в корень.

Проверь после завершения нового деплоя:
- `https://kitsuesports.space/`
- `https://kitsuesports.space/players/hayson`
- `https://kitsuesports.space/players/tw1ntle`
- `https://kitsuesports.space/assets/embedded-04-eeb1dbc29fc6.webp`

Если после этого остаётся `ERR_TOO_MANY_REDIRECTS`, причина уже в настройке доменов/прокси вне `vercel.json`: проверь redirect rules в Vercel и Cloudflare.
