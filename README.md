# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta32 (build 232) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta32 (`global-beta`)

• [BETA 32 • Исправление автоприменения шрифтов на Android 17 / OriginOS 7 (`com.bbk.theme 24.1.0.2`)]
  1) Исправлен ложный клик по некликабельной метке цены «Бесплатно» / «Free» (`tv_preview_new_price`) на карточке шрифта-контейнера: теперь движок нажимает строго по кнопке действия «Загрузить» / «Download» (`center_layout`);
  2) Устранены ложные сбросы экрана превью шрифта за доли секунды на `com.bbk.theme 24.1.0.2`: `VBlankView` в блоке рекомендаций при видимом футере больше не считается ошибкой загрузки, добавлен пропуск спиннера `load_layout`, а проверка `cur_font_type` (`-777`) больше не даёт ложный `-3`, если одна из системных таблиц Android 17 не приняла запись;
  3) Добавлен повторный тап по кнопке «Применить» после анимации открытия Activity, увеличено окно ожидания после 5-секундной блокировки `STOP_APP_SWITCHES` Android 15–17 (шаг `FONT_STAGE_RESET`) и добавлена телеметрия `FONT_PREVIEW_RESULT` / `FONT_DOWNLOAD_TAP`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta32 (232)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta32.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b32/OriginOS-Studio-Global-Beta-1.4.0-beta32.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
