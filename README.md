# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta29 (build 229) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta29 (`global-beta`)

• [BETA 29 • Исправление установки шрифтов и Apple iOS 26.4 Emoji на iQOO / Global OriginOS (Индия, Азия, Европа, РФ)]
  1) Устранена ошибка `ERR: invalid font file: /sdcard/Download/...`: добавлена защита от двойного запуска (`FONT_APPLY_IN_PROGRESS`), уникальное имя файла без ведущей точки (`stage_font_<ts>.ttf` + `fsync`) и резервная копия в `externalCacheDir` для `uid 2000`;
  2) Устранена ошибка `START_FONT_DOWNLOAD_RC=0` (включая `iQOO 15R` / индийский кластер): Студия теперь проверяет все 10 слотов и умеет мгновенно переиспользовать **любой уже скачанный бесплатный шрифт пользователя** из системной базы `ResDbUtils` вообще без выхода в сеть;
  3) Ускорена установка тяжёлого 35.3 МБ пакета `Apple iOS 26.4 Emoji` в 5–10 раз: упаковка больших эмодзи-шрифтов (> 6 МБ) переведена на `ZipEntry.STORED` без повторного сжатия PNG-глифов + увеличен запас ожидания распаковки;
  4) Убраны сырые технические логи (`START_FONT_DOWNLOAD_RC=...`) из уведомлений — вместо них показываются понятные подсказки на русском и английском;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta29 (229)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta29.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b29/OriginOS-Studio-Global-Beta-1.4.0-beta29.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
