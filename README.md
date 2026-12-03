# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta41 (build 241) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta41 (`global-beta`)

• [BETA 41 • Полноценные квадратные живые стеклянные иконки 1×1 (OriginOS 7)!]
  1) Новая строго квадратная стеклянная плитка 1×1 (`@id/widget_icon_tile`, настраиваемый размер 54 / 58 / 60 / 64 / 68 dp под сетку рабочего стола) с отдельной подписью под стеклом (можно включить или скрыть) и плавным подбором скругления углов (`setMaterialCornerRadius` + `G2`) под выбранную форму значков Vivo (от квадрата до круга);
  2) Значок внутри живого стекла берётся прямо из активного иконпака (`.apk` / `.itz` / `.mtz`), персональной замены приложения или заводской иконки приложения с автоматическим снятием однотонной непрозрачной подложки (`AdaptiveIconDrawable.getForeground()` + 4-связный BFS flood-fill с защитой внутренних полостей). Доступны 3 режима глифа: «Иконпак / Цвет» (по умолчанию), «Белый хрусталь» (стиль iOS 26 Clear) и «Цвет обоев» (акцент Material You);
  3) Живое стекло 1×1 работает с кристальной чёткостью (`chooseMaterialBlurIteration(4)`, `CT=2 / groupID=3`) и автоматически следует системному тумблеру стекла OriginOS 7 через `LiveThemeSyncService` (`JOB_ID_GLASS_SYNC`);
  4) Отдельная карточка «Живые стеклянные иконки 1×1 (OriginOS 7)» на вкладке «Виджеты» с живым превью, переключателями режима/размера/подписи и кнопками быстрого добавления на рабочий стол, а также обновлённые стеклянные превью в экране выбора приложения и сохранение настроек в пресетах;
• [BETA 40] Кристальная чёткость `chooseMaterialBlurIteration(4)` 1-в-1 со штатными виджетами OriginOS 7 + автосинхронизация с системным стеклом;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta41 (241)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta41.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b41/OriginOS-Studio-Global-Beta-1.4.0-beta41.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
