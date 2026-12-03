# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta49 (build 249) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta49 (`global-beta`)

• [BETA 49 • Фикс иконки самой Студии (ручная замена + сторонние паки) и прямой Binder IContentProvider с AttributionSource для Android 17!]
  1) Исправлена главная причина, из-за которой иконка самой «Студии OriginOS» на рабочем столе оставалась синей даже после ручной точечной замены (`Azulox`, `websitemonitor` и др.): в `Bridge.renderInternal` проверка `!hasExplicitOverride` всегда срабатывала при экспорте `.itz` (`hasExplicitOverride=false`) и перезаписывала выбранный пользователем значок фирменным синим градиентом. Дополнительно исправлена опечатка `hash < 0 → hash > 0` в `Bridge.renderForTheme` для компонентов `pkg#Activity`, защищён быстрый кэш импортированных `.itz` от перекрытия ручной замены, а при активном стороннем иконпаке или Nothing Dot Matrix без ручной замены Студия теперь использует чистый векторный глиф без синей подложки;
  2) Исправлена ошибка `SecurityException: Given calling package android does not match caller's uid 2000` в `ShizukuVivoThemeHelper` на OriginOS 7 / Android 17 (Vivo X500 Pro): добавлен прямой Binder IPC `callSettingsProviderDirect` через `IActivityManager.getContentProviderExternal("settings")` + `IContentProvider.call` с честным `AttributionSource(uid=2000, pkg="com.android.shell")` и патчем `ContextImpl`/`ContentResolver`, плюс добавлен вариант `/system/bin/settings --user 0 put`, `--extra _user:i:0` в `content call` и обязательное логирование критичных ключей (`themed_icon_enabled`, `pref_redraw_third_app`, `theme_customization_overlay_packages`);
  3) Убрана обрезка ошибок `themed_icon_enabled` в `GlobalOriginDirectApplier.verifyAndFallbackPostSyncFromApp` (`themedPut=...`, компактный формат `IAE(restricted-sys-key)`, событие `SHELL_SETTINGS_BLOCKED`), а в секцию `[6c]` «Диагностики прошивки» добавлен вывод флагов безопасности ADB/разработчика Vivo (`adb_enabled`, `adb_wifi_enabled`, `persist.security.adbinput`, `persist.vivo.adb.settings`);
• [BETA 48] 4-канальная верифицируемая запись `Settings`, страховочный контур `appCtx` (переключил Live Monet на X500 Pro), очистка `CLASSPATH` 4G-демона, `last_helper.log` в диагностике;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta49 (249)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta49.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b49/OriginOS-Studio-Global-Beta-1.4.0-beta49.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
