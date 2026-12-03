# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta42 (build 242) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta42 (`global-beta`)

• [BETA 42 • Перекрас и плавная анимация 1×1 живых иконок + поддержка .otf шрифтов + Журнал уведомлений 🔔!]
  1) Исправлен перекрас значков внутри 1×1 живого стекла: добавлен режим по умолчанию «Как в Студии» (`GLYPH_MODE_STUDIO_AUTO`), который 1-в-1 подхватывает активный цвет значков Студии (Обои, Системный стиль Vivo, Свои пары, Базовые цвета, `iOS 26 Hue`) без выбеливания и принудительно окрашивает глиф по альфа-каналу (`SRC_IN`), чтобы даже составные иконки из иконпаков точно перекрашивались;
  2) Исправлена искажённая квадратная анимация при выходе из приложения обратно на 1×1 живую иконку: на `@id/widget_icon_tile` добавлены `android:clipToOutline="true"` и 4 прозрачных скруглённых `Outline`-шейпа под выбранную форму значков (`circle`, `squircle`, `soft`, `square`), а клик запуска приложения в режиме живого стекла привязан строго к квадратной плитке (без прямоугольного корня) — `BBKLauncher2` сворачивает окно прямо в скруглённую форму иконки;
  3) Добавлена поддержка бинарно-валидных шрифтов OpenType CFF (`.otf` / `OTTO` с проверкой целостности всех таблиц `CFF`/`CFF2` и `SFNT`), а также усилен автотап в `apply_font` (`load_layout`-защита + повторные нажатия при медленной загрузке карточки бесплатного шрифта-контейнера);
  4) Добавлен единый «🔔 Журнал подсказок и уведомлений» (`StudioNotificationsLog`): все всплывающие подсказки программы автоматически сохраняются целиком (до 40 записей без обрезки по 2 строкам) и доступны в 1 нажатие через кнопку «🔔» со счётчиком в верхней шапке и на вкладке «Система»;
• [BETA 41] Полноценные квадратные живые стеклянные иконки 1×1 (54..68 dp, извлечение из иконпака со снятием подложки BFS);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta42 (242)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta42.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b42/OriginOS-Studio-Global-Beta-1.4.0-beta42.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
