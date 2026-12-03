# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta50 (build 250) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta50 (`global-beta`)

• [BETA 50 • Быстрая и стабильная установка шрифтов с 1 попытки без перекидывания в меню тем + ускорение на OriginOS 7!]
  1) Устранена главная причина долгой установки шрифтов (по 5–7 попыток) и последующего перекидывания в меню случайной темы:
     • в `ShizukuVivoThemeHelper` добавлен межпроцессный замок-вытеснитель `/data/local/tmp/oos_font_apply.pid` (`claimFontApplyOwnership` / `isFontApplyStillOwner`) — при повторном запуске старый осиротевший процесс `apply_font` немедленно завершается и больше никогда не открывает карточки тем/шрифтов после установки;
     • в `putSettingVerified` добавлен быстрый circuit-breaker `sShellSettingsWriteBlocked`: если `SettingsProvider` не принимает запись от `uid 2000` (OriginOS 7 / защищённые ключи), хелпер больше не запускает 100+ лишних дочерних процессов `cmd`/`settings`/`content`, ускоряя установку шрифтов и иконок на 10–25 секунд;
     • в `waitAndConfirmFontApplyUiWithStatus` убран лишний шторм опросов `SettingsProvider` каждые 200 мс (short-circuit `!cur.equals(beforeLink)`), в `copyStageFontDirViaThemeContentOnly` убраны повторные переоткрытия случайных тем при уходе из окна Тем, а в `installFontFileViaThemeData` добавлен `shouldRollbackFontLink` — уже установленный пользовательский шрифт больше никогда не откатывается назад;
  2) В `GlobalOriginDirectApplier.runCustomTtfApplyWorker` фоновый поток переведён на `appCtx` вместо `Activity`, чтобы итоговый статус установки шрифта (`✅` или причина ошибки) гарантированно записывался в Журнал уведомлений 🔔 даже при пересоздании экрана после смены системного шрифта;
  3) В `prepareSystemBeforeApply` убран лишний предварительный сброс `themed_icon_enabled=0` до применения иконок — на OriginOS 7 (Vivo X500 Pro) включённый системный тумблер «Применить цвета к значкам» теперь сохраняется при установке иконок;
• [BETA 49] Исправлена покраска иконки самой «Студии OriginOS» (ручная замена + сторонние иконпаки, подтверждено на Vivo X500 Pro), прямой Binder `IContentProvider` с `AttributionSource` и необрезанная диагностика;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta50 (250)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta50.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b50/OriginOS-Studio-Global-Beta-1.4.0-beta50.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
