# OriginOS Studio (Global)

**Версия:** `1.3.26 (build 147) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.26 (`global`)

• [Совместимость шрифтов с Android 17 / OriginOS 7 (com.bbk.theme 24.1+) и беспроводное сопряжение iQOO 15R]
  1) Адаптация к OriginOS 7 / Android 17 (`com.bbk.theme 24.1.0.2`): `initThemeAppInstance` больше не зависит от обфусцированного имени поля `ThemeApp.C`, а проверка `cur_font_type` работает одновременно с `Settings.System` и `Settings.Secure`;
  2) Беспроводная отладка на Android 14–17 (включая `iQOO 15R`): переход на официальный API 34+ `NsdManager.registerServiceInfoCallback` + `WifiManager.MulticastLock`, автоперебор всех локальных Wi-Fi IP (`wlan0`) и явного IP при `ECONNREFUSED`, плюс понятная подсказка про разделённый экран;
  3) Расширенная диагностика совместимости: теперь в отчёт автоматически пишутся итоги применения шрифтов (`rc`/`stdout`/`stderr`), статус движка/Shizuku, текущий симлинк `/data/vfonts/VivoFont.ttf`, `Settings.Secure` и структура `ThemeApp`/`DisassembleApplyItem`;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.26 (147)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.26.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.26/OriginOS-Studio-Global-1.3.26.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
