# KITSU Esports — важные настройки публикации

## Что проверено и исправлено в этой версии

- Сохранена текущая структура сайта: `index.html`, `players/` и `assets/`.
- Убраны проектные redirect-правила из `vercel.json`. Они не нужны для канонических профилей и не должны конкурировать с перенаправлениями домена.
- Оставлена настройка Vercel `cleanUrls`, чтобы файлы `players/<ник>.html` открывались как `/players/<ник>`.
- На главной статичное изображение формы остаётся видимым, пока видео действительно не начнёт воспроизводиться. Если autoplay заблокирован или видео не загрузилось, блок не остаётся пустым.
- Для видео главной установлен `preload="metadata"`, чтобы не загружать весь ролик заранее.
- Видео перекодированы в компактные H.264/VP9-файлы; изображения формы оптимизированы для веба.
- Удалён повторный GIF-файл; страницы используют общий `assets/agent.gif`.
- Удалён случайный файл `download`, который был дубликатом `.gitignore`.
- Проверены локальные ссылки на ресурсы, canonical URL, sitemap и структурированные данные профилей.
- Имена игроков приведены к единому виду; у MORB1E имя не указывается.

## Структура

- `index.html` — главная страница и разделы сайта.
- `players/` — шесть отдельных профилей игроков.
- `assets/` — изображения и видео.
- `vercel.json` — настройки статического деплоя.
- `robots.txt` и `sitemap.xml` — индексация.

## Важно: настройка домена в Vercel

Основной адрес сайта: `https://kitsuesports.space`.

1. Открой Vercel → нужный проект → Settings → Domains.
2. Установи `kitsuesports.space` как Primary Domain.
3. Если подключён `www.kitsuesports.space`, оставь только одно правило перенаправления: `www` → `kitsuesports.space`.
4. Удали обратное правило `kitsuesports.space` → `www.kitsuesports.space` в Vercel, Cloudflare или другом прокси.
5. Если используется Cloudflare, проверь Redirect Rules / Page Rules и режим SSL/TLS. Не должно быть второго противоположного редиректа.
6. DNS-записи должны совпадать с теми, которые Vercel показывает в настройках домена.

`ERR_TOO_MANY_REDIRECTS` может возникать из-за конфликта настроек домена или прокси вне репозитория. ZIP исправляет проектные правила, но не может самостоятельно изменить настройки домена в аккаунте Vercel или Cloudflare.

## После загрузки на GitHub

Распакуй архив прямо в корень репозитория: `index.html`, `vercel.json`, `assets/` и `players/` должны лежать на одном уровне. Не загружай папку-обёртку архива как дополнительный уровень.

После нового Production Deployment проверь:

- `https://kitsuesports.space/`
- `https://kitsuesports.space/players/hayson`
- `https://kitsuesports.space/players/tw1ntle`
- `https://kitsuesports.space/players/shavrizy`
- `https://kitsuesports.space/players/famlikus`
- `https://kitsuesports.space/players/yaderiya`
- `https://kitsuesports.space/players/morb1e`
- `https://kitsuesports.space/assets/embedded-04-eeb1dbc29fc6.webp`

Затем отправь `https://kitsuesports.space/sitemap.xml` в Google Search Console и Яндекс Вебмастер.
