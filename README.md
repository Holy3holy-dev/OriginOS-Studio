# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta55 (build 255) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta55 (`global-beta`)

• [BETA 55 • Автоматическая покраска 27 значков Google сразу вместе с паком без отдельных пунктов и диалогов!]
  1) Полностью автоматический перекрас значков Google на OriginOS 7 / Android 17 (`Vivo X500 Pro V2621_RU` и др.):
     • когда после применения пака `com.bbk.theme` сбрасывает `themed_icon_enabled = 0`, а Android 17 блокирует прямую запись `Settings.System` (`IAE(restricted-sys-key)`), `ShizukuVivoThemeHelper` прямо в том же процессе применения сам открывает штатный экран лаунчера `LaunchColorStyleSettings`, включает системный переключатель `id/icon_follow_system_color_switch` («Применять цвет к значкам», а при необходимости и главный тумблер `id/system_color_change_switch`), дожидается `themed_icon_enabled = 1` и мягко закрывает окно обратно;
     • благодаря `<originostheme>1</originostheme>` и `content/config.xml` в наших `.itz` лаунчер включает перекрас напрямую за ~200 мс без сброса установленного пака (плюс встроена жёсткая защита: если на экзотической теме вдруг появится диалог сброса темы — он отменяется автоматически);
     • на Android 15 / 16 (OriginOS 5 / 6) этот шаг вообще не запускается (0 мс задержки, мгновенный no-op);
  2) Чистый интерфейс без лишних пунктов и шагов для Google:
     • полностью убран всплывающий диалог «1 шаг для Google» и отдельный пункт перекраса Google на экране стилей — все 27 значков Google красятся сразу вместе с выбранным стилем/паком;
     • в `verifyAndFallbackPostSyncFromApp` исключён повторный сброс уже активного `themed_icon_enabled = 1`;
• [BETA 54] Фикс установки шрифтов на Android 16/17 (`iQOO I2304`, без обрыва `a >= 5` + оффлайн `ResPreviewLocal` с авто-откатом на `ResPreviewOnline`) и фикс иконки Студии / стеклянного ободка в `Nothing Dot Matrix`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta55 (255)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta55.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b55/OriginOS-Studio-Global-Beta-1.4.0-beta55.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
