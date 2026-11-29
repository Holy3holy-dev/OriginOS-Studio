# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta27 (build 227) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta27 (`global-beta`)

• [BETA 27 • Исправление монохромного перекраса системных иконок Google на Global OriginOS]
  1) Восстановлен запуск синхронизации перекраса Google (`wakeLauncherAndPulseGoogleMonochromeSync`) после перезапуска `com.android.launcher3`: ранее в `beta26` этот метод не вызывался, а `com.bbk.theme` (`ApplyServiceImpl`) сбрасывал `themed_icon_enabled=0`, из-за чего `BBKLauncher2` отрисовывал системные иконки Google цветными при холодном старте;
  2) Добавлен чистый двойной фронт `material_you_overlay_enable: 0 -> 1` перед `themed_icon_enabled: 0 -> 1` (в прямом импульсе и в фоновом вотчдоге) — это гарантированно пробуждает оба системных наблюдателя `gdr$gdb` в `BBKLauncher2` и запускает `doThemeIconChange()` по живому рабочему столу;
  3) При включённом перекрасе Google гарантируется генерация модуля лаунчера (`com.android.launcher3` / `com.bbk.launcher2` / `compatMix`) даже при применении кэшированных `.itz`, без поломки формы папок, размера иконок и анимации сворачивания;
  4) Поднята версия автосинхронизации (`227`): после обновления достаточно открыть Студию и вернуться на рабочий стол (перекрас Google подхватится через ~1.5 сек автоматически);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta27 (227)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta27.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b27/OriginOS-Studio-Global-Beta-1.4.0-beta27.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
