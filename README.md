# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta25 (build 225) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta25 (`global-beta`)

• [BETA 25 • Новая двойная тактика для иконок Google: 100% свои PNG для папок и дока без бейджа + чистый перекрас SystemUI]
  1) Подмена иконок Google на 100% свои PNG (папки и док): прямо во вкладке «Значки» добавлена кнопка «✨ Подменить иконки Google на свои (папки и док)». Нативные закреплённые ярлыки BBKLauncher2 берут настоящую отрендеренную иконку из активного APK-иконпака (Material 3 White и др.), импортированного .itz/.mtz (включая 3D-стекло Super26), стилей Студии или кастомного фото (кнопка «✎» напротив каждого приложения Google), свободно кладутся в любые папки (1×1, 2×1, 3×3) и нижний док БЕЗ углового бейджа на Vivo и АВТОМАТИЧЕСКИ обновляются при каждой смене пака, стиля или цвета;
  2) Чистая починка штатного перекраса SystemUI (VivoThemeOverlayController): формат `Settings.Secure["theme_customization_overlay_packages"]` приведён к эталонному формату OriginOS (`ffRRGGBB`, строковые `material_you_overlay_enable: "1"` и `_applied_timestamp`, `color_index: "-1"`), убраны гарантированно отбиваемые под `uid=2000` (Shizuku/Shell) попытки `FabricatedOverlay` / `ThemeIconManager` и выдержана пауза перекомпиляции `com.android.systemui:accent / :neutral` перед включением `themed_icon_enabled = 1`;
• [100% EN-локализация и индикатор версии] Все новые элементы переведены на английский в `StudioLocale`, в верхней шапке отображается `Global Beta • v1.4.0-beta25 (225)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta25.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b25/OriginOS-Studio-Global-Beta-1.4.0-beta25.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
