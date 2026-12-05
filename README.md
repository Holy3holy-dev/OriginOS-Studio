# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta68 (build 268) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta68 (`global-beta`)

• [BETA 68 • Исправления стекла iOS 26, анимации закрытия и чистых значков 1×1 (без бейджа)]
  1) Фикс анимации закрытия приложений (репорт Doni на iQOO Z11 5G): добавлены незаметные осевые альфа-якоря на кромке стеклянных и полупрозрачных импортированных иконок (.itz/.mtz) — иконки больше не раздуваются и не прыгают при сворачивании на рабочий стол.
  2) Фикс «тающего» стекла iOS 26 на системных (Галерея, Телефон, Сообщения) и Часах: устранена отправка чёрного MONOCHROMATIC 000000 на чёрных обоях (заменён на хрустальный SPRITZ DCE6F6) и понижен порог детектора прозрачной линзы в упаковщике — стеклянный кант и квадрат часов больше не исчезают.
  3) Чистые иконки 1×1 без синего значка палитры в углу: на Global режимом по умолчанию включён «Виджет 1×1», а быстрые ярлыки (SberPay, оплата, QR, чаты) теперь тоже можно ставить как чистые виджеты 1×1 в стиле пака или стекла без бейджа и без стирания маской.
• [BETA 67] Пакетное добавление 1×1 виджетов, компактный выбор, скругление углов 0–100% и динамическая расцветка стекла;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta68 (268)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta68.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b68/OriginOS-Studio-Global-Beta-1.4.0-beta68.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
