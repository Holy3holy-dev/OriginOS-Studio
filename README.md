# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta43 (build 243) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta43 (`global-beta`)

• [BETA 43 • Живое стекло 1×1 при добавлении списком, очередью и через «Сервисы Google»!]
  1) Исправлено добавление приложений списком (1 кнопкой «＋», группой галочками или через «Сервисы Google»): при включённом «Живом стекле 1×1» диалог теперь автоматически работает в режиме настоящих стеклянных виджетов 1×1 (`GLOBAL_PIN_WIDGET`), без молчаливого отката на статические нестеклянные ярлыки `ShortcutManager`, а переключение режима сразу обновляет превью и подсказку;
  2) В `OriginIconWidgetProvider` добавлена полноценная очередь пакетов (`setPendingPinQueue` / `getPendingPinQueue`) со сроком жизни 3 минуты и автопродлением на каждом шаге: отметьте сразу несколько приложений (например, 5 сервисов Google) — при активном движке они добавятся подряд автоматически, а без движка при перетаскивании «Иконка 1×1» из витрины будут привязываться друг за другом по порядку с живым стеклом и подсказкой, какое приложение следующее;
  3) Устранена гонка в `OriginIconWidgetProvider.refreshAll` (теперь перед перерисовкой автоматически подхватывается следующий пакет из очереди), а одиночная кнопка «➕ Добавить стеклянную иконку 1×1» очищает старую очередь, чтобы всегда честно открывать экран выбора;
• [BETA 42] Перекрас 1×1 живых иконок «Как в Студии», плавная анимация выхода по скруглённому Outline, поддержка `.otf` шрифтов и Журнал уведомлений `🔔`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta43 (243)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta43.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b43/OriginOS-Studio-Global-Beta-1.4.0-beta43.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
