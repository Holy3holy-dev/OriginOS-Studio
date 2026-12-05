# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta60 (build 260) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta60 (`global-beta`)

• [BETA 60 • Механизм перекраса и стильный истинный AMOLED #000000 из китайской версии CN 2.9.15!]
  1) Правильный истинно чёрный AMOLED (`#000000`): вместо тёмно-серого градиента и цветной мини-иконки теперь используется чистая чёрная подложка `#000000`, контрастный перекрашенный глиф выбранной палитры (`ensureAmoledReadableForeground`) и деликатный тонкий кант `1.25f`. Синхронизировано везде: системные/сторонние значки, 27 значков Google в лаунчере, подложки капсул 2×1/1×2/2×2, фирменная иконка Студии и `DynamicSystemTintEngine` (сохраняя исходный оттенок палитры).
  2) Продвинутый CN-движок извлечения и перекраса глифов (`isValidAdaptiveMonochrome`, `recolorIsolatedForegroundLogo`, `carveInternalStructureInMask`, `applyMultiColorDuotonePolish`, гравюра DoG + Собель, двухтоновые векторы `IconResolver.composeVivoSimpleIconLayers`): отбраковывает битые глухие `<monochrome>` слои, сохраняет внутренние вырезы (Roblox, щиты, эмблемы), убирает белые/градиентные плашки и аккуратно выделяет сложные игровые значки во всех стилях (Material You, Жидкое стекло, iOS 26 Стекло, AMOLED).
• [BETA 59] Исправлена установка шрифтов под SELinux Android 16 (Kabel и др.), ускорено применение, очистка кэша `hybrid_A*.itz`, текстура альфа-перфорации Nothing Dot Matrix;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta60 (260)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta60.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b60/OriginOS-Studio-Global-Beta-1.4.0-beta60.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
