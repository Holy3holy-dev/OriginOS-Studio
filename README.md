# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta34 (build 234) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta34 (`global-beta`)

• [BETA 34 • Нормальная установка всех виджетов прямо из Студии!]
  1) На Vivo BBKLauncher2 (OriginOS 5–7 Global/CN, где стандартный `requestPinAppWidget` молча отклоняется белым списком `ConfirmActivity`): добавлена прямая вставка виджетов в 1 касание через `VivoAddWidgetActivity` (при активном встроенном движке) и мгновенный переход прямо в витрину виджетов Студии в лаунчере через официальный deep-link `JumpOriginWidgetActivity` (`vivo://com.bbk.launcher2/origin`, работает без root и Shizuku!);
  2) На Funtouch OS и сторонних лаунчерах (Octopi, Nova и др.) в `requestPinAppWidget` теперь передаются живое превью `EXTRA_APPWIDGET_PREVIEW` и callback `ACTION_STUDIO_WIDGET_PINNED` с мгновенным применением Живого стекла сразу после добавления;
  3) Во все 10 XML-описаний виджетов добавлены точные `targetCellWidth`/`targetCellHeight` для корректной сетки Android 12–17, а в диагностику `[6b]` добавлен статус обработчика `CONFIRM_PIN_APPWIDGET` и `JumpOriginWidgetActivity`;
• [BETA 33] Включает аппаратное «Живое стекло» OriginOS 7 (Liquid Glass) для виджетов 1×1 и всех 9 фирменных виджетов;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta34 (234)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta34.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b34/OriginOS-Studio-Global-Beta-1.4.0-beta34.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
