# OriginOS Studio (Global)

**Версия:** `1.3.22 (build 143) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.22 (`global`)

• [Исправление монохромного перекраса системных иконок Google на Global OriginOS]
  1) Восстановлен запуск синхронизации перекраса Google (`wakeLauncherAndPulseGoogleMonochromeSync`) после перезапуска `com.android.launcher3`: ранее `com.bbk.theme` (`ApplyServiceImpl`) сбрасывал `themed_icon_enabled=0`, а при холодном старте лаунчера `gdr$gda` подгружал настройки асинхронно, из-за чего системные иконки Google оставались цветными;
  2) Добавлен чистый двойной фронт `material_you_overlay_enable: 0 -> 1` перед `themed_icon_enabled: 0 -> 1` (в прямом импульсе и в фоновом вотчдоге) — это гарантированно пробуждает оба системных наблюдателя `gdr$gdb` в `BBKLauncher2` и запускает `doThemeIconChange()` по живому рабочему столу;
  3) При включённом перекрасе Google гарантируется генерация модуля лаунчера (`com.android.launcher3` / `com.bbk.launcher2` / `compatMix`) даже для кэшированных `.itz`, без поломки формы папок, размера иконок и анимации сворачивания;
  4) Поднята версия автосинхронизации (`143`): после обновления достаточно открыть Студию и вернуться на рабочий стол (перекрас Google подхватится через ~1.5 сек автоматически);
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.22 (143)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.22.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.22/OriginOS-Studio-Global-1.3.22.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
