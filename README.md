# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta30 (build 230) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta30 (`global-beta`)

• [BETA 30 • Чёткий 1:1 растяг 2×1 / 1×2 / 2×2 без мыла + исправление шрифтов и редиректов окна Тем]
  1) Полностью переработан рендер растянутых капсул 2×1, 1×2 и 2×2: убран старый 76% круглый кроп с радиальным размытием краёв (`0.72..1.0`). Теперь фон капсулы точно подстраивается под цвет самой иконки, а значок внутри переносится в чётком масштабе 1:1 без мыла и уменьшения;
  2) Устранено повторное перекидывание телефона в окно «Применить» Vivo Темы после установки шрифта (больше не нужно принудительно останавливать Студию и тыкать «Применить» по много раз): если Фаза 1 уже активировала шрифт на рабочем симлинке, Студия завершает установку без отката и лишних ретраев;
  3) Исправлено частичное применение шрифта («в системе и приложениях оставался дефолтный»): после активации шрифта отправляется мягкий системный импульс `font_weight_adjustment`, обновляющий `Typeface` во всех открытых и системных приложениях без их закрытия + защищён фоновый воркер обновления шрифта от гонок;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta30 (230)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta30.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b30/OriginOS-Studio-Global-Beta-1.4.0-beta30.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
