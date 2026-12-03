# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta44 (build 244) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta44 (`global-beta`)

• [BETA 44 • Устранение плоских серых 1×1 виджетов без преломления при добавлении списком!]
  1) Устранена гонка инициализации `VivoBlurRender` (`CT=2 / groupID=3`) при добавлении виджетов 1×1 списком и очередью: раньше `setMaterial` успевал отправиться до посадки `AppWidgetHostView` в видимый `Workspace` и кэшировался в `INITIALIZED_SIGNATURES`, из-за чего добавленные списком иконки оставались плоскими серыми без линзы и световой кромки;
  2) Добавлен трекер свежепривязанных виджетов (`FRESH_BOUND_TS`, окно 15 сек), принудительный `invalidateWidget` в `onAppWidgetOptionsChanged` и `OriginIconWidgetConfigActivity.tryAutoFinishForPendingPin`, а также двойной отложенный прогрев `scheduleLiveGlassSettle` (650 мс и 1600 мс) уже на видимом рабочем столе;
  3) При пакетном добавлении через движок экран теперь автоматически переходит на рабочий стол с последующей полной переинициализацией стекла (`forceReapplyLiveGlassAll` через 700 / 1600 мс), а кнопки «🔄 Обновить на столе» тоже выполняют полную переинициализацию материала (исправляют и уже стоящие плоские 1×1 виджеты в 1 нажатие);
• [BETA 43] Очередь 1×1 виджетов на 3 мин, авторежим `GLOBAL_PIN_WIDGET` для списков и сервисов Google без отката на `ShortcutManager`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta44 (244)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta44.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b44/OriginOS-Studio-Global-Beta-1.4.0-beta44.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
