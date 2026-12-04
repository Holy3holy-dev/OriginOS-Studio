# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta53 (build 253) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta53 (`global-beta`)

• [BETA 53 • Полное устранение чёрного экрана «Нет ресурсов» на всех иконках (100% оффлайн ResPreviewLocal)!]
  1) Коренная причина чёрного экрана «Нет ресурсов» в системных «Темах» Vivo (`ResPreviewOnline`):
     • `ResPreviewOnline` при каждом применении ходил в сеть (`*-theme-api.vivoglobal.com`), а системный `NetworkUtilities.getConnectionType()` в `com.bbk.theme` возвращает `0` («нет сети») при активном VPN (`TYPE_VPN == 17`), при непринятом соглашении `show_userinstructions_7000` (или после сброса данных «Тем») и при таймаутах регионального кластера (`eu-theme-api.vivoglobal.com`) — из-за чего скрывался футер с кнопкой «Применить» и появлялось «Нет ресурсов»;
  2) Все операции применения иконок, полных тем, сброса, чистого Material You и локальных шрифтов переведены на родной оффлайн-экран `ResPreviewLocal`:
     • `ResPreviewLocal` наследует `ResBasePreview`, при `mIsInnerRes = true` вообще не вызывает сетевую загрузку (`startLoadOnlineInfo`) и мгновенно показывает активную кнопку «Применить» — работает даже с VPN, в Авиарежиме, в любом регионе мира и без первого входа в «Темы»;
     • при невозможности запуска `ResPreviewLocal` на редких прошивках (`rc < 0` или `-4`) срабатывает мгновенный автоматический откат на усиленный `ResPreviewOnline`;
  3) Усилен резервный контур `ResPreviewOnline`:
     • `queryActiveOverseasDetailsUri` теперь динамически находит `getDetailsUriForOverseas()` на любых версиях `com.bbk.theme` (включая `v24.1`/`v24.2`, где обфусцированный класс сменился с `og` на `t3`/`ih`);
     • добавлено распознавание «Нет ресурсов» / «Нет подключения» во 2-й фазе ожидания (без 33-секундного зависания), автоматическое закрытие пустого экрана (`dismissThemePreviewIfVisible`) и понятная подсказка при `FAIL_REASON=NO_RESOURCES`;
• [BETA 52] Чистая установка шрифтов без скачивания чужих тем (`zooking`), без сброса в дефолт и без перекидывания из Telegram;
• [BETA 51] Полный 3D-рендер стекла на всех не-Google приложениях + живые стеклянные Часы/Календарь + полупрозрачная альфа Google-значков на OriginOS 7;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta53 (253)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta53.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b53/OriginOS-Studio-Global-Beta-1.4.0-beta53.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
