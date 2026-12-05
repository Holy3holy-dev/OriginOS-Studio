# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta64 (build 264) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta64 (`global-beta`)

• [BETA 64 • Кастомизация Always-On Display (AOD) и OLED-редактор без сброса иконок и шрифта!]
  1) Перенесены автономный генератор `screenclock` (`VivoAodEngine`, `pattern="4"`) и интерактивный OLED-редактор `AodStudioDialog`: 6 стилей часов (включая режим «Без часов — только виджет»), встроенные виджеты, пресеты `.kwgt` на AOD, загрузка своего фото/PNG, выбор цвета, подложки, позиции и масштаба.
  2) В Каталог добавлена категория «Стили AOD (8)» с готовыми OLED-пресетами и быстрым переносом любых `.kwgt` на экран выключенного дисплея, а на главный экран Мастерской — карточка Always-On Display с живым превью.
  3) Реализован 100% изолированный канал применения AOD (`apply_aod` по компоненту `0x72` без `0x6f` через чистый слот-носитель с авто-исключением сбойных слотов и включением тумблера `NightPearl`): пользовательские иконки и системный шрифт полностью сохраняются.
• [BETA 63] Автономный движок виджетов KWGT на рабочий стол (без KWGT Pro) + 8 облачных `.kwgt`-пресетов;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta64 (264)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta64.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b64/OriginOS-Studio-Global-Beta-1.4.0-beta64.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
