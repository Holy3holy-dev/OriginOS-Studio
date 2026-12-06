# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta71 (build 271) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta71 (`global-beta`)

• [BETA 71 • Исправление перекраса иконок Google на Global (Android 15/16/17)!]
  1) Строгая проверка `color_source` в Monet JSON (`doesOverlayJsonMatchTarget`): если система сбросила палитру на обои (`home_wallpaper`), Студия распознаёт рассинхрон и принудительно восстанавливает пресетную палитру;
  2) Исправлен ранний пропуск импульса в Shizuku (`executePulseGoogleTintIfNeeded`): проверка совпадения Monet JSON выполняется до 12-секундного дедупликатора, а после записи JSON выдерживается пауза 450 мс до фронта `0→1`;
  3) Усилен пост-синк верификатор (`verifyAndFallbackPostSyncFromApp`) и синхронизация палитры: при несовпадении JSON выполняется повторная запись + пауза 450 мс + фронт `0→1`, добавлен отложенный импульс при возврате на рабочий стол и уточнён расчёт дневного цвета глифа (`system_neutral2_700`, `n2Chroma`);
• [BETA 70] 1-в-1 паритет живых 1×1→4×4 стеклянных иконок со статичными в доке и папках (54 dp, объёмный 3D-глиф iOS 26, нативная G2-оптика и двухслойная ночная маска);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta71 (271)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta71.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b71/OriginOS-Studio-Global-Beta-1.4.0-beta71.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
