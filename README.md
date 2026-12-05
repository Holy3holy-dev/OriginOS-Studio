# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta59 (build 259) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta59 (`global-beta`)

• [BETA 59 • Исправление установки шрифтов (Kabel и др.), ускорение применения иконок/шрифтов, автоочистка кэша и текстура Nothing Dot Matrix!]
  1) Установка шрифтов на Android 16 (OriginOS 6, подтверждено на iQOO I2505_RU): устранена причина зависания и возврата к стоковому шрифту, когда SELinux запрещал `stat` маркера внутри `/data/bbkcore/theme/.dwd/.../F/`. Детектор `isFontStageCopyCompleted` теперь отслеживает обновление `mtime` каталога контейнера и завершение переноса в системных флагах, корректно переводя установку в Фазу 1 распаковки `/data/vfonts/`.
  2) Скорость применения и экономия памяти: уменьшен вес и ускорен рендеринг растянутых капсул 2×1/1×2/2×2 (`320×160` / `320×320`), убран 3.5-секундный холостой цикл ожидания там, где SELinux закрывает `config.xml`, закэшированы флаги `sShellSettingsWriteBlocked` и `ResPreviewLocal` по `Build.FINGERPRINT` без 19 повторных `fork/exec`, а автоочистка `pruneOldIconPacksKeepingRecent` теперь удаляет старые `hybrid_A*.itz` (устранена утечка 5+ ГБ кэша).
  3) Nothing Dot Matrix на Global: фирменная точечная матрица перенесена в альфа-канал `launcher/icon_bg_one.png`, благодаря чему 27 значков Google сохраняют перфорированную текстуру даже после системного `BlendMode.SRC_IN`.
• [BETA 58] Настоящее 3D «Жидкое стекло» с ярким хрустальным кантом и бликом на значках Google и системных иконках Vivo;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta59 (259)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta59.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b59/OriginOS-Studio-Global-Beta-1.4.0-beta59.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
