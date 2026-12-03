# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta36 (build 236) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta36 (`global-beta`)

• [BETA 36 • Исправление «Живого стекла» на Global OriginOS 7 + механизм добавления виджетов и PNG-превью из CN Beta 69!]
  1) Живое стекло видно в статике на рабочем столе (не только при перетаскивании): добавлены штатные команды `setMaterialForceUpdateBg(true)` и `enableMaterialG2Style(true)` (как в системном TimeManager Vivo), исправлен `finalOpacity=1.0f` в пресете «Чистое», убран повторный `invalidateAllWidgets()` после добавления (который сбрасывал `VivoBlurRender`), добавлена лёгкая хрустальная вуаль с бликом по контуру и безопасные радиусы 16dp/20dp;
  2) Исправлено залипание при добавлении 2-го и последующих виджетов подряд без перезапуска Студии: перенесён чистый механизм CN Beta 69 с мгновенным открытием витрины виджетов `JumpOriginWidgetActivity` (Global `com.android.launcher3` + CN `com.bbk.launcher2`) с флагами свежего запуска `FLAG_ACTIVITY_NEW_TASK | CLEAR_TOP | MULTIPLE_TASK`;
  3) Перенесены все 10 чётких индивидуальных `xxhdpi` PNG-превью виджетов из CN Beta 69 (`preview_origin_*.png`) — каждый виджет в витрине лаунчера теперь отображается с красивой карточкой!
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta36 (236)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta36.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b36/OriginOS-Studio-Global-Beta-1.4.0-beta36.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
