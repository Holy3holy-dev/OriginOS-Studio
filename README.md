# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta19 (build 219) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta19 (`global-beta`)

• [BETA 19 • Исправлены стеклянные 3D-темы Xiaomi .mtz / Vivo .itz (Super26) и переключение паков туда-обратно] Устранена проблема бледных/тёмно-серых глифов на непокрытых приложениях и значке Google G в стеклянных 3D-темах (где чёрный объектив камеры в центре сбивал детектор тона), исправлен парсер модулей `icons` в Xiaomi `.mtz` с `theme_values.xml` первым файлом и добавлена постоянная библиотека импортированных `.itz / .mtz` наборов прямо в диалоге выбора иконпаков для возврата любого пака в 1 касание;
• [BETA 19 • Исправлен ярлык SberPay без шторки «По ссылке ничего не нашлось»] Удалена подстановка синтетических URI в банковский DeepLinkActivity; закреплённые и динамические ярлыки запускаются напрямую через системный ShortcutService (`LauncherApps.startShortcut` / `getShortcutIntent`) с разрешением BAL на Android 14–16 и автопоиском актуального ID ярлыка;
• [BETA 19 • Покраска обновлённого Google Gemini и Chrome Beta в любых паках] Добавлены канонические алиасы и защита от фильтрации для новых компонентов Google Gemini (`bard` / `robin`) и Chrome Beta/Dev/Canary, а в тёмных карточных APK-иконпаках добавлена автоочистка белых адаптивных подложек;
• [BETA 19 • Improved Full English Localization] Complete, natural English translation across all Studio tabs, Beta Engine, App Shortcuts Themer, 1×1 Icon Widgets, Setups, Wireless Debugging, and Online Catalog.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta19.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b19/OriginOS-Studio-Global-Beta-1.4.0-beta19.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
