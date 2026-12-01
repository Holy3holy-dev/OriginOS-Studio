# OriginOS Studio (Global)

**Версия:** `1.3.25 (build 146) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.25 (`global`)

• [Чёткий 1:1 растяг 2×1 / 1×2 / 2×2 без мыла + исправление шрифтов и редиректов окна Тем]
  1) Полностью переработан рендер растянутых капсул 2×1, 1×2 и 2×2: убран старый 76% круглый кроп с радиальным размытием краёв (`0.72..1.0`). Теперь фон капсулы точно подстраивается под цвет самой иконки, а значок внутри переносится в чётком масштабе 1:1 без мыла и уменьшения;
  2) Устранено повторное перекидывание телефона в окно «Применить» Vivo Темы после установки шрифта (больше не нужно принудительно останавливать Студию и тыкать «Применить» по много раз): если Фаза 1 уже активировала шрифт на рабочем симлинке, Студия завершает установку без отката и лишних ретраев;
  3) Исправлено частичное применение шрифта («в системе и приложениях оставался дефолтный»): после активации шрифта отправляется мягкий системный импульс `font_weight_adjustment`, обновляющий `Typeface` во всех открытых и системных приложениях без их закрытия + защищён фоновый воркер обновления шрифта от гонок;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.25 (146)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.25.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.25/OriginOS-Studio-Global-1.3.25.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
