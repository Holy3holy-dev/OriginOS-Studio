# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta40 (build 240) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta40 (`global-beta`)

• [BETA 40 • Кристальная чёткость 1-в-1 как у штатных виджетов OriginOS 7 + автоматическое управление системой!]
  1) Исправлена главная причина мыльности фона в beta39: в штатном профиле `STRONG` (`e9.e` / `TimeManager`) лаунчер OriginOS 7 передаёт `chooseMaterialBlurIteration(4)` (режим высокой чёткости без мыльного даунскейла буфера), а не `2`. Теперь профили «Авто → STRONG», «Оригинал», «Яркое» и «Хрусталь» используют `chooseMaterialBlurIteration(4)` + `blurRadius=0.02f` — фон внутри виджета становится кристально чётким, а линзовое преломление по краям совпадает со штатным «Аккумулятором устройства» и папками;
  2) Добавлен режим по умолчанию «Авто (Система)» с фоновой синхронизацией (`LiveThemeSyncService` / `JOB_ID_GLASS_SYNC` на системных URI без root и Shizuku): считывает системный тумблер `realtime_blur_state`, уровень `vivo_textures_effects_state` (`0=STRONG`, `1=MEDIUM`, `2=WEAK`), `launcher_widget_support_blur`, `launcher_folder_blur_style`, `power_save_type` и 3-й слой `vivo.widget.material.launcher.alpha`. Включено в системе — работает 1-в-1 на всех 13 виджетах и 1×1-иконках; выключено в системе — материал чисто снимается через `clearMaterial` с откатом на обычную карточку;
  3) Точные таблицы OriginOS 7 (`e9.e` STRONG / `e9.c` MEDIUM / `e9.b` Яркое / `e9.a` WEAK), увеличенный радиус углов 26 dp для карточек 2×2/4×2 и 20 dp для 4×1/2×1 (1-в-1 со штатными виджетами), плюс «Хрусталь» с усиленной линзой `200/90` (`e9.e.l`) и живая диагностика системных ключей в строке статуса;
• [BETA 39] Починено живое стекло в покое (`CT=2` / `groupID=3` / `InnerStrokeLight`), возвращены все 13 виджетов и настройки;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta40 (240)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta40.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b40/OriginOS-Studio-Global-Beta-1.4.0-beta40.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
