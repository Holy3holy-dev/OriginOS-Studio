# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta66 (build 266) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta66 (`global-beta`)

• [BETA 66 • Исправление применения Apple iOS 26.4 Emoji (35.3 МБ) и крупных шрифтов на OriginOS 5/6!]
  1) Устранён баг порога >20 МБ в `ShizukuVivoThemeHelper.prepareStageCarrierFontDir`: добавлен SELinux-совместимый детектор `isPathPresentUnderSelinux` (EACCES vs ENOENT) и `resolveTargetCarrierItzFileNames`, чтобы реальный пакет `<pkgId>.itz` (`102074.itz` и др.) всегда записывался в `.dwd/.../F/` вне зависимости от размера архива эмодзи.
  2) Устранена гонка преждевременного завершения копирования 70+ МБ `.itz` в `copyStageFontDirViaThemeContentOnly`: добавлена полная LRU-ротация чистых носителей (с исключением отравленного `100001200/102363`), перебор до 4 слотов и ожидание фиксации `theme_id` / стабилизации mtime (до 24 с / 48 с на распаковку).
• [BETA 65] Кастомизация экрана блокировки `VivoLockscreenEngine` + `LockscreenStudioDialog` (`apply_lockscreen`, `category=5`, `lock_id=-13`);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta66 (266)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta66.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b66/OriginOS-Studio-Global-Beta-1.4.0-beta66.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
