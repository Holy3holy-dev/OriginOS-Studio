# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta57 (build 257) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta57 (`global-beta`)

• [BETA 57 • 100% автопокраска 27 значков Google из любого исходного состояния + ускорение применения в 2.5× (подтверждено на живом iQOO I2505_RU)!]
  1) Закрыт краевой случай `themed_icon_enabled=1` при `material_you_overlay_enable=0`:
     • при выключении главного переключателя в «Системном стиле» Vivo оставляет скрытый `themed_icon_enabled=1`, но Google-иконки не красятся, пока не включены ОБА флага;
     • в `ShizukuVivoThemeHelper` введена единая проверка `isSystemGoogleTintEnabledNow()` (`themed_icon_enabled == 1 && material_you_overlay_enable == 1`): теперь при любом выключенном тумблере (хоть оба `0/0`, хоть `1/0`, хоть `0/1`) автоматика сама открывает `LaunchColorStyleSettings`, доводит оба флага до `1/1`, закрывает окно и красит все 27 значков Google сразу вместе с паком!
  2) Ускорение применения в 2.5× (47 с -> ~19 с) на устройствах с блокировкой `Settings.System` от shell:
     • в `putSettingVerified` устранён ложный сброс circuit-breaker `sShellSettingsWriteBlocked = false` на ключах, значение которых уже совпадало до записи (например `theme_style=general`);
• [BETA 56] Живой фикс таймаута `uiautomator dump` (`UI_DUMP_TIMEOUT_MS=5000 мс` вместо `1800 мс` на OriginOS 6/7, где дамп идёт 2.3–2.5 с), строгая проверка `rc == 0` против `START_SWITCHES_CANCELED` и защита от старого скрытого префа `KEY_GOOGLE_AUTO_TINT=false`;
• [BETA 55] Автоматическая покраска Google без отдельного пункта и диалогов;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta57 (257)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta57.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b57/OriginOS-Studio-Global-Beta-1.4.0-beta57.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
