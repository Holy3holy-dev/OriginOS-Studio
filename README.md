# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta35 (build 235) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta35 (`global-beta`)

• [BETA 35 • Исправление детекции Global BBKLauncher2 (`com.android.launcher3`) при установке виджетов из Студии!]
  1) Исправлена ошибка из Beta 34, из-за которой на Global OriginOS (где лаунчер `BBKLauncher2.apk` носит пакет `com.android.launcher3`, а `ConfirmActivity` не имеет `CATEGORY_DEFAULT`) Студия уходила в `requestPinAppWidget` и показывала только «Подтвердите добавление» без самого окна;
  2) Теперь `BBKLauncher2` на Global определяется напрямую по `getActivityInfo(ConfirmActivity)` и `sourceDir` (`BBKLauncher`), после чего сразу срабатывает прямая вставка через `VivoAddWidgetActivity` (при активном движке) или мгновенный переход в витрину виджетов Студии через `JumpOriginWidgetActivity`!
• [BETA 33–34] Аппаратное «Живое стекло» OriginOS 7 (Liquid Glass) для 1×1 и всех 9 виджетов + точные сетки `targetCellWidth`/`targetCellHeight` + живое превью `EXTRA_APPWIDGET_PREVIEW`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta35 (235)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta35.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b35/OriginOS-Studio-Global-Beta-1.4.0-beta35.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
