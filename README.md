# OriginOS Studio (Global)

**Версия:** `1.3.28 (build 149) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.28 (`global`)

• [Исправление установки iOS Emoji и крупных шрифтов (> 20–24 МБ)]
  1) Снят жёсткий лимит размера 20/24 МБ в движке подготовки `.itz` (`prepareStageCarrierFontDir`): крупные наборы эмодзи (`Apple iOS 26.4 Emoji`, `35.3 МБ` и аналоги) теперь корректно упаковываются и копируются в носитель тем;
  2) Исправлена проверка существующих и скопированных `.itz` под SELinux Android 16/17 (`EACCES` против `ENOENT` в `/data/bbkcore/theme/.dwd/.../F/`), добавлена запись целевого имени `<pkgId>.itz` (`102074.itz`);
  3) Усилено фоновое копирование `copyStageFontDirViaThemeContentOnly`: увеличено окно ожидания до 60с (`120` тиков), добавлен LRU-перебор носителей шрифтов с исключением сбойных слотов (`100001200`/`102363`), а таймаут `dumpUiHierarchySafe` увеличен до `5000 мс` для тяжёлых экранов OriginOS 6/7;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.28 (149)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.28.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.28/OriginOS-Studio-Global-1.3.28.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
