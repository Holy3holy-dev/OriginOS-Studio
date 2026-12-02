# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta31 (build 231) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta31 (`global-beta`)

• [BETA 31 • Совместимость шрифтов с Android 17 / OriginOS 7 (com.bbk.theme 24.1+) и беспроводное сопряжение iQOO 15R]
  1) Адаптация к OriginOS 7 / Android 17 (`com.bbk.theme 24.1.0.2`): `initThemeAppInstance` больше не зависит от обфусцированного имени поля `ThemeApp.C`, а проверка `cur_font_type` работает одновременно с `Settings.System` и `Settings.Secure`;
  2) Беспроводная отладка на Android 14–17 (включая `iQOO 15R`): переход на официальный API 34+ `NsdManager.registerServiceInfoCallback` + `WifiManager.MulticastLock`, автоперебор всех локальных Wi-Fi IP (`wlan0`) и явного IP при `ECONNREFUSED`, плюс понятная подсказка про разделённый экран;
  3) Расширенная диагностика совместимости: теперь в отчёт автоматически пишутся итоги применения шрифтов (`rc`/`stdout`/`stderr`), статус движка/Shizuku, текущий симлинк `/data/vfonts/VivoFont.ttf`, `Settings.Secure` и структура `ThemeApp`/`DisassembleApplyItem`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta31 (231)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta31.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b31/OriginOS-Studio-Global-Beta-1.4.0-beta31.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
