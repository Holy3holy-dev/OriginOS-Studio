# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta26 (build 226) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta26 (`global-beta`)

• [BETA 26 • Исправление круглых папок/ячеек, обрезки в папках, круглого Chrome и сброса экрана блокировки]
  1) Больше никаких круглых папок, круглых пустых ячеек ○ и кривых виджетов: устранена гонка с фоновым `com.bbk.theme` (`ApplyThemeHelper.initCurResFilesMsg -> setDefaultIconMode` / `ThemeFilesUtil.saveThemeIconConfig`), который на Global OriginOS сбрасывал `explore_theme_icons_radius_style` в `0` (Круг). Теперь Студия дожидается завершения `SystemStyleApply`, синхронизирует все 3 ключа радиуса (включая `explore_launcher_icons_radius_style`) и страхует их после перезапуска лаунчера (при обновлении геометрия починится автоматически);
  2) Устранена обрезка круглых иконок в открытых папках: учтён системный зум `62/59` (`1.05085x`) в `BBKLauncher2 IconManager.getOldExistThemeIcon()` — верхний потолок диаметра на 140% откалиброван до `222px` (`233.3px <= 240px` после зума), а `foldericonwidth` удерживается в заводском безопасном диапазоне `42..48dp`;
  3) Chrome на ярлыке Google больше не становится круглым на чёрных обоях: алгоритм `sampleIconEdgeColor` переписан на лучевой сэмплинг самого внешнего ободка иконки, чтобы белый контур `Chrome` в `Material 3 White` не цеплял внутреннее чёрное кольцо логотипа;
  4) Защита от сброса экрана блокировки при применении значков: в режиме «Только значки» Студия больше не включает принудительно `change_lockscreen_wallpaper_enable=1`, выставляет `Settings.Secure["apply_theme_type"]=2` (блокируя отправку `unlockId`/`applyUnlockStyle` в SystemUI из `ApplyThemeHelper.sendSuccessBroadcast`), отфильтровывает случайные `lockscreen/`/`wallpaper/` из импортированных архивов и сохраняет/восстанавливает ключи экрана блокировки через `LockscreenStateSnapshot`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta26 (226)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta26.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b26/OriginOS-Studio-Global-Beta-1.4.0-beta26.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
