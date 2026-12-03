# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta51 (build 251) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta51 (`global-beta`)

• [BETA 51 • Настоящее 3D-стекло на всех иконках + прозрачные Google-значки в режиме «Стекло» на OriginOS 7!]
  1) Устранена причина «винегрета» в стилях «iOS 26 Жидкое стекло» и «Стекло OriginOS» (по живому тесту на Vivo X500 Pro / Android 17 с включённым перекрасом Google):
     • в `DynamicSystemTintEngine.shouldRenderAllNonGoogleAppsInItz` добавлены оба стеклянных стиля (`ICON_STYLE_IOS26_GLASS` и `ICON_STYLE_ORIGIN_GLASS`) — теперь все не-Google приложения (включая Телефон, Камеру, Файлы, Настройки, Telegram и значки в папках) больше не выпадают в плоский системный `ThemedIconDrawable`, а рендерятся полноценной 3D-стеклянной линзой с хрустальным ободком и бликами;
     • в гибридной сборке для стеклянных стилей включены живые стеклянные Часы и Календарь (`enableDynamicGlassIcons`), а стиль «Стекло OriginOS» переведён на полноценный оптический рендер `VivoThemePackager.renderAppPng`;
  2) Полупрозрачное стекло для 27 защищённых значков Google (`Chrome`, `Gmail`, `YouTube`, `Карты`, `Play Маркет` и др.) на OriginOS 7 / Android 17:
     • добавлен `VivoThemePackager.resolveGlassThemedIconBgAlpha(...)`: при непрозрачной маске `icon_mask.png=0xFFFFFFFF` (обязательной на Android 17) модуль `com.android.launcher3/theme_values.xml` теперь передаёт прямую стеклянную полупрозрачность (`~35%–49%`, с привязкой к ползунку прозрачности) вместо почти глухих `92%`, а `resolveEffectiveColorSource` гарантирует запись этого модуля в стеклянных стилях на OriginOS 7;
     • на OriginOS 6 (`SDK <= 36`) сохранена прежняя формула под полупрозрачную маску `0x18FFFFFF` без регрессий;
• [BETA 50] Быстрая установка шрифтов с 1 попытки (PID-замок, circuit-breaker `sShellSettingsWriteBlocked`, без перекидываний в меню тем, безопасный откат и `appCtx` для Журнала 🔔) + сохранение `themed_icon_enabled` на OriginOS 7;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta51 (251)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta51.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b51/OriginOS-Studio-Global-Beta-1.4.0-beta51.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
