# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta45 (build 245) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta45 (`global-beta`)

• [BETA 45 • Фикс стеклянных значков на OriginOS 7 / Android 17 (Vivo X500 Pro и др.)!]
  1) Устранена причина «пустых стеклянных плиток без глифов» на прошивках OriginOS 7 / Android 17 (SDK 37, BBKLauncher2 17.0.0.436): в стеклянных стилях («Стекло OriginOS» / «Изумрудный Кристалл» и «Жидкое стекло iOS 26») на Android 17+ базовая маска `launcher/icon_mask.png` теперь формируется полностью непрозрачной (`0xFFFFFFFF`), а не полупрозрачной `0x18FFFFFF` (9.4% альфы, которая на Android 17 через `DST_IN` стирала глифы на рабочем столе, в доке, папках и тостах);
  2) Прозрачная стеклянная линза для защищённых значков Google при этом сохраняется в отдельном `launcher/icon_google_mask.png`, а при распаковке старых/импортированных стеклянных `.itz` на OriginOS 7+ маска автоматически исправляется до `0xFFFFFFFF`;
  3) Поведение на OriginOS 6 (Android 16) сохранено без изменений; в диагностический отчёт добавлен вывод политики маски и фактической `maxAlpha` активного `/data/bbkcore/theme/launcher/icon_mask.png`;
• [BETA 44] Устранение плоских серых 1×1 виджетов без преломления при добавлении списком (`scheduleLiveGlassSettle` 650/1600 мс, `forceReapplyLiveGlassAll` на видимом рабочем столе);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta45 (245)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta45.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b45/OriginOS-Studio-Global-Beta-1.4.0-beta45.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
