# KITSU Esports — Official Website

Официальный сайт киберспортивной организации **KITSU Esports** по Counter-Strike 2.
Основной домен: https://kitsuesports.space/

## Текущий состав CS2

- **HAYSON — Макс**: In-Game Leader (IGL), капитан.
- **TW1NTLE — Костя**: Star.
- **SHAVRIZY — Даня**: Anchor.
- **FAMLIKUS — Степан**: AWPer.
- **YADERIYA — Саня**: Rifler.
- **MORB1E**: Substitute (имя публично не указано).

Профили игроков доступны по адресам `/players/<ник>`. Основной игровой ник используется как имя профиля, а предоставленное игроком имя добавлено как публичный альтернативный вариант. Полные фамилии не добавлялись, поскольку они не были предоставлены.

## SEO и индексация

В проекте настроены: 
- отдельные HTML-профили игроков с `ProfilePage`, `Person` и `BreadcrumbList` в JSON-LD;
- сущность организации `KITSU Esports` и связи с профилями игроков;
- canonical, Open Graph и Twitter Card метаданные;
- `sitemap.xml` со страницами главной и игроков;
- `robots.txt` с адресом карты сайта;
- единый основной хост `https://kitsuesports.space`.

**Важно:** разметка и запрос переиндексации помогают поисковикам обнаруживать и понимать страницы, но не гарантируют конкретный сниппет, Knowledge Panel или дату обновления выдачи. После публикации отправьте sitemap в Google Search Console и Яндекс Вебмастер и запросите переобход изменённых URL.

## Производительность

Большие встроенные изображения и видео вынесены в `assets/` вместо хранения в виде Base64 внутри HTML/JavaScript. Это уменьшает размер `index.html`, позволяет браузеру отдельно кешировать медиафайлы и снижает объём повторной загрузки главной страницы. Для изображений используется асинхронное декодирование и отложенная загрузка; видео получают `preload="none"`. Статические ресурсы `/assets/` кешируются на длительный срок.

## Публикация

1. Распакуйте архив в корень репозитория GitHub.
2. Загрузите все файлы и папку `assets/`, не исключая новые `embedded-*` файлы.
3. Создайте Deploy в Vercel.
4. В Vercel добавьте `kitsuesports.space` и `www.kitsuesports.space`; основной адрес — без `www`.
5. Убедитесь, что DNS обоих хостов настроен на Vercel. Редирект с `www` на основной домен задан в `vercel.json`.
6. В Google Search Console и Яндекс Вебмастере отправьте `https://kitsuesports.space/sitemap.xml`.

## Контакты

- Сайт: https://kitsuesports.space/
- Telegram: https://t.me/kitsues
- Email: kitsuesports@gmail.com
- YouTube: https://youtube.com/@kitsu-esports
