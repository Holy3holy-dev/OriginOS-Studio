# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta48 (build 248) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta48 (`global-beta`)

• [BETA 48 • Фикс записи системных настроек и перекраса Google-значков на OriginOS 7 / Android 17 (Vivo X500 Pro и др.)!]
  1) Исправлена критическая проблема OriginOS 7 / Android 17 (выявленная по дампу Vivo X500 Pro V2621_RU): ранее `runCmdQuiet("settings", "put", ...)` молча не записывал ключи `Settings.System` и `Settings.Secure` (`themed_icon_enabled`, `pref_redraw_third_app`, `theme_custom_system_color_mode`, `explore_launcher_icons_radius_style`, `theme_customization_overlay_packages`). Теперь `ShizukuVivoThemeHelper` использует 4-канальную верифицируемую запись с проверкой read-back: прямой Binder `ContentResolver(com.android.shell)` → `/system/bin/cmd settings put --user 0` → `/system/bin/settings put --user 0` → `/system/bin/content call --user 0`, плюс честное логирование `WARN_SETTING_PUT_FAIL` при отказе и вывод реального состояния `themed`/`matYou`/`sysMode`/`redraw`/`putFail` в лог;
  2) Добавлен независимый страховочный контур `verifyAndFallbackPostSyncFromApp` в `GlobalOriginDirectApplier`: после применения `.itz` и импульса `pulse_google_tint` проверяет реальные значения в `Settings.System`/`Secure`/`Global` и при отказе shell-канала дописывает их напрямую из процесса Студии (`WRITE_SECURE_SETTINGS` / `WRITE_SETTINGS`);
  3) Очищен унаследованный `CLASSPATH` и гарантирован `/system/bin` в `PATH` дочерних процессов встроенного 4G-демона `StudioShellDaemon`, добавлен `--user 0` в `pm grant`, `appops set` и вотчдог Google-значков, а проверка палитры `doesOverlayJsonMatchTarget` теперь гарантированно заменяет устаревший системный JSON (например, `RAINBOW`);
  4) Обновлена «Диагностика прошивки»: добавлен статус `WRITE_SECURE_SETTINGS` в `[2]`, убраны заблокированные `hiddenapi`-вызовы в `[6c]` (заменены на чистый расчёт по `FtBuild.getTierLevel()` и `FtFeature`) и включён `last_helper.log` в `[7]`;
• [BETA 47] Покраска иконки Студии (`LaunchActivity.png`), ручные точечные замены в импортированных `.itz`/`.mtz`, идемпотентный импульс `pulse_google_tint`, кнопка выгрузки APK лаунчера;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta48 (248)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta48.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b48/OriginOS-Studio-Global-Beta-1.4.0-beta48.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
