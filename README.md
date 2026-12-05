# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta62 (build 262) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta62 (`global-beta`)

• [BETA 62 • Единый светлый хрусталь стеклянной подложки у сторонних и системных иконок!]
  1) Выровнена стеклянная подложка в стиле «Жидкое стекло OriginOS» (`Bridge.drawLiquidGlassBackdrop`): в тёмной теме сторонние иконки (Яндекс, RuStore, Маруся и др.) больше не проваливаются в тёмно-бордовый тон (`Tone 16/11`), а используют светлую хрустальную линзу (`Tone 90–96`) с согласованной прозрачностью и световым кантом — 1 в 1 с системными и Google значками («Альбомы», YouTube, Google Play).
  2) Хрустальный нижний кант в `VivoThemePackager` (`createDeformLauncherBgPng` / `createStyledCardLauncherBgPng`) для 1x2/2x2 карточек.
• [BETA 61] Установка тем с 1 нажатия (автоперебор при `uiState == 0` и настоящая LRU-ротация слотов), единый цвет глифов в Жидком стекле и сохранение импортированных паков (`OneYou_Adaptive.itz` и др.) при смене стиля;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta62 (262)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta62.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b62/OriginOS-Studio-Global-Beta-1.4.0-beta62.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
