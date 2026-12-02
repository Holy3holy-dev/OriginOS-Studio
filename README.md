# OriginOS Studio (Global)

**Версия:** `1.3.27 (build 148) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.27 (`global`)

• [Исправление автоприменения шрифтов на Android 17 / OriginOS 7 (`com.bbk.theme 24.1.0.2`)]
  1) Исправлен ложный клик по некликабельной метке цены «Бесплатно» / «Free» (`tv_preview_new_price`) на карточке шрифта-контейнера: теперь движок нажимает строго по кнопке действия «Загрузить» / «Download» (`center_layout`);
  2) Устранены ложные сбросы экрана превью шрифта за доли секунды на `com.bbk.theme 24.1.0.2`: `VBlankView` в блоке рекомендаций при видимом футере больше не считается ошибкой загрузки, добавлен пропуск спиннера `load_layout`, а проверка `cur_font_type` (`-777`) больше не даёт ложный `-3`, если одна из системных таблиц Android 17 не приняла запись;
  3) Добавлен повторный тап по кнопке «Применить» после анимации открытия Activity, увеличено окно ожидания после 5-секундной блокировки `STOP_APP_SWITCHES` Android 15–17 (шаг `FONT_STAGE_RESET`) и добавлена телеметрия `FONT_PREVIEW_RESULT` / `FONT_DOWNLOAD_TAP`;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.27 (148)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.27.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.27/OriginOS-Studio-Global-1.3.27.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
