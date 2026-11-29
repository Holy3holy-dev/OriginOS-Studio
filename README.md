# OriginOS Studio (Global)

**Версия:** `1.3.20 (build 141) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.20 (`global`)

• [Новая двойная тактика для иконок Google: 100% свои PNG для папок и дока без бейджа + чистый перекрас SystemUI]
  1) Подмена иконок Google на 100% свои PNG (папки и док): прямо во вкладке «Значки» добавлена кнопка «✨ Подменить иконки Google на свои (папки и док)». Нативные закреплённые ярлыки BBKLauncher2 берут настоящую отрендеренную иконку из активного APK-иконпака (Material 3 White и др.), импортированного .itz/.mtz (включая 3D-стекло Super26), стилей Студии или кастомного фото (кнопка «✎» напротив каждого приложения Google), свободно кладутся в любые папки (1×1, 2×1, 3×3) и нижний док БЕЗ углового бейджа на Vivo и АВТОМАТИЧЕСКИ обновляются при каждой смене пака, стиля или цвета;
  2) Чистая починка штатного перекраса SystemUI (VivoThemeOverlayController): формат `Settings.Secure["theme_customization_overlay_packages"]` приведён к эталонному формату OriginOS (`ffRRGGBB`, строковые `material_you_overlay_enable: "1"` и `_applied_timestamp`, `color_index: "-1"`), убраны гарантированно отбиваемые под `uid=2000` (Shizuku/Shell) попытки `FabricatedOverlay` / `ThemeIconManager` и выдержана пауза перекомпиляции `com.android.systemui:accent / :neutral` перед включением `themed_icon_enabled = 1`;
• [100% EN-локализация и индикатор версии] Все новые элементы переведены на английский в `StudioLocale`, в верхней шапке отображается `Global • v1.3.20 (141)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.20.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.20/OriginOS-Studio-Global-1.3.20.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
