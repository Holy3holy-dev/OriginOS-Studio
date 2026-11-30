# OriginOS Studio (Global)

**Версия:** `1.3.24 (build 145) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.24 (`global`)

• [Исправление установки шрифтов и Apple iOS 26.4 Emoji на iQOO / Global OriginOS (Индия, Азия, Европа, РФ)]
  1) Устранена ошибка `ERR: invalid font file: /sdcard/Download/...`: добавлена защита от двойного запуска (`FONT_APPLY_IN_PROGRESS`), уникальное имя файла без ведущей точки (`stage_font_<ts>.ttf` + `fsync`) и резервная копия в `externalCacheDir` для `uid 2000`;
  2) Устранена ошибка `START_FONT_DOWNLOAD_RC=0` (включая `iQOO 15R` / индийский кластер): Студия теперь проверяет все 10 слотов и умеет мгновенно переиспользовать **любой уже скачанный бесплатный шрифт пользователя** из системной базы `ResDbUtils` вообще без выхода в сеть;
  3) Ускорена установка тяжёлого 35.3 МБ пакета `Apple iOS 26.4 Emoji` в 5–10 раз: упаковка больших эмодзи-шрифтов (> 6 МБ) переведена на `ZipEntry.STORED` без повторного сжатия PNG-глифов + увеличен запас ожидания распаковки;
  4) Убраны сырые технические логи (`START_FONT_DOWNLOAD_RC=...`) из уведомлений — вместо них показываются понятные подсказки на русском и английском;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.24 (145)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.24.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.24/OriginOS-Studio-Global-1.3.24.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
