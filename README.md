# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta58 (build 258) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta58 (`global-beta`)

• [BETA 58 • Настоящее «Жидкое стекло» с ярким хрустальным кантом и бликом на значках Google и системных иконках Vivo (подтверждено на живом iQOO I2505_RU)!]
  1) Устранена причина, по которой значки Google (YouTube, Google Play, Chrome, Gmail и др.) и системные адаптивные значки Vivo в режиме «Жидкое стекло» выглядели плоскими, без стеклянного канта:
     • BBKLauncher2 рисует подложку `ThemedIconDrawable` из альфа-карты `launcher/icon_google_mask.png`, целиком перекрашивая её через `BlendMode.SRC_IN(colorBg)`;
     • раньше для тёмного стекла в `com.android.launcher3/theme_values.xml` записывался тёмно-синий `colorBg` (`#C32F344B`, Tone 22), из-за чего `SRC_IN` перекрашивал белый стеклянный кант в почти чёрный цвет и он сливался с обоями;
     • в `VivoThemePackager` добавлен `resolveGlassThemedIconBgRgb` — теперь оба стеклянных стиля («Жидкое стекло» и «iOS 26 Жидкое стекло») используют хрустальный светлый `colorBg` (Tone 82–96 с мягким оттенком палитры), а в `launcher/icon_bg_one.png` и `launcher/icon_google_mask.png` пишется специализированная оптическая альфа-карта `createGlassThemedIconAlphaMaskPng` (ультра-прозрачный центр ~13% для просвечивания обоев + верхний мениск-блик + нижний рефлекс + непрерывный 360° хрустальный кант).
  2) В `normalizeStageLauncherDirForGlobal` добавлена защита `bothTranslucentGlass`, не дающая затирать оптическую стеклянную карту упрощённой подложкой; в `DynamicSystemTintEngine` модуль `com.android.launcher3/theme_values.xml` формируется безусловно для обоих стеклянных стилей на OriginOS 6 и OriginOS 7, а растровые `icons/*.png` сохраняют исходную палитру `colorsForThemeExport`.
• [BETA 57] 100% автопокраска 27 значков Google из любого исходного состояния (`isSystemGoogleTintEnabledNow`) + ускорение применения в 2.5×;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta58 (258)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta58.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b58/OriginOS-Studio-Global-Beta-1.4.0-beta58.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
