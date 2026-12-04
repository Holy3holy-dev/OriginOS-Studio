# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta52 (build 252) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta52 (`global-beta`)

• [BETA 52 • Чистая установка шрифтов без чужих тем (zooking), без сброса в дефолт и без перекидывания из Telegram!]
  1) Устранена причина скачивания/применения чужой темы (напр. `zooking`) при установке шрифта:
     • добавлен `ShizukuVivoThemeHelper.isDownloadOnlyWithoutApplyInXml(...)` и защита в `findApplyButtonCenterInXml` — хелпер больше никогда не нажимает по `download_btn` / `center_layout`, если карточка темы показывает «Скачать/Загрузить» без «Применить»;
  2) Вдвое короче и быстрее цепочка установки шрифта (`installFontFileViaThemeData`):
     • Шаг 0 («левый шрифт #1» / сброс в `RobotoStatic-Regular.ttf`) теперь запускается только при реально активном контейнере (`isCarrierFontCurrentlyActive`), исключая сброс в дефолтный шрифт и перезагрузку UI `com.bbk.theme` перед копированием;
     • если `.itz` шрифта-носителя хранится на `/sdcard/.dwd/.../F/` и уже обновлён напрямую, этап копирования через тему (`zooking`) полностью пропускается (с автоматическим резервом только при необходимости);
     • добавлен отдельный circuit-breaker `sCurFontTypeWriteBlocked` для `cur_font_type=-777`, убирающий лишние `fork()` на каждом шаге;
  3) Полностью убрано самовольное перекидывание в «Темы» после выхода пользователя (напр. в Telegram):
     • при уходе из окна `com.bbk.theme` во всех циклах (`copyStageFontDirViaThemeContentOnly`, `waitAndConfirmCarrierUnpackUiWithStatus`, `waitAndConfirmFontApplyUiWithStatus`) установка немедленно останавливается, не открывая карточку шрифта поверх других приложений; а если Фаза 1 уже активировала новый шрифт, успех фиксируется без лишней Фазы 2;
• [BETA 51] Полный 3D-рендер стекла на всех не-Google приложениях + живые стеклянные Часы/Календарь + полупрозрачная альфа Google-значков на OriginOS 7;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta52 (252)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta52.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b52/OriginOS-Studio-Global-Beta-1.4.0-beta52.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
