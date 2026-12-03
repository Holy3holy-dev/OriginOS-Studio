# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta46 (build 246) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta46 (`global-beta`)

• [BETA 46 • Крупные кастомные иконпаки, системные иконки Vivo и чёткие силуэты игр/МЭШ в Material 3!]
  1) Ползунок «Размер значков на рабочем столе» (90%–135%) теперь реально масштабирует и импортированные кастомные иконпаки (`.itz`/`.mtz`) вместе с их маской и подложками (`supplementImportedNestedZipInPlace`), и карточки сторонних APK-иконпаков (отсечена внешняя мягкая тень `drop shadow` и прозрачные поля `AdaptiveIconDrawable`, чтобы кастомные иконпаки совпадали по крупности 1:1 с Material 3);
  2) Расширена таблица системных алиасов Vivo в `IconResolver` (Настройки, Галерея, Камера, Файлы, Телефон, Сообщения, Часы, Календарь, Погода, Заметки, Темы, Здоровье, Кошелёк, Облако, Игры) и добавлен подбор популярных префиксов/суффиксов (`ic_`, `_alt`, `_1`, `_dark`, `_light`);
  3) Улучшен движок извлечения глифов Material 3 (`ColorLogic`): устойчивый 96-й перцентиль (единичный блик не стирает градиентные логотипы вроде «МЭШ»), защита от пустого круга (`< 4%`) и сплошной кляксы (`> 78%`), а также полноцветный 3-канальный RGB-рельеф и цветной Собель — сложные игровые и цветные значки (МЭШ, Brawl Stars, Plants vs Zombies) теперь дают чёткий узнаваемый глиф;
• [BETA 45] Фикс стеклянных значков на OriginOS 7 / Android 17 (Vivo X500 Pro): непрозрачная маска `0xFFFFFFFF` + автолечение старых `.itz`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta46 (246)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta46.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b46/OriginOS-Studio-Global-Beta-1.4.0-beta46.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
