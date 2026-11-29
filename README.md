# OriginOS Studio (Global)

**Версия:** `1.3.21 (build 142) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.21 (`global`)

• [Исправление круглых папок/ячеек, обрезки в папках, круглого Chrome и сброса экрана блокировки]
  1) Больше никаких круглых папок, круглых пустых ячеек ○ и кривых виджетов: исправлена инвертированная Global-шкала радиуса (`0=Круг`, `1=One UI`, `2=Заводской OriginOS`, `3=Квадрат`) и устранена гонка с фоновым `com.bbk.theme` (`ApplyThemeHelper.initCurResFilesMsg -> setDefaultIconMode` / `ThemeFilesUtil.saveThemeIconConfig`), который сбрасывал `explore_theme_icons_radius_style` в `0` (Круг). Теперь Студия дожидается завершения `SystemStyleApply`, синхронизирует все 3 ключа радиуса (включая `explore_launcher_icons_radius_style`) и страхует их после перезапуска лаунчера (при обновлении геометрия починится автоматически);
  2) Устранена обрезка круглых иконок в открытых папках: учтён системный зум `62/59` (`1.05085x`) в `BBKLauncher2 IconManager.getOldExistThemeIcon()` — верхний потолок диаметра на 140% откалиброван до `222px` (`233.3px <= 240px` после зума), а `foldericonwidth` удерживается в заводском безопасном диапазоне `42..48dp`;
  3) Chrome на ярлыке Google больше не становится круглым на чёрных обоях: алгоритм `sampleIconEdgeColor` переписан на лучевой сэмплинг самого внешнего ободка иконки, чтобы белый контур `Chrome` в `Material 3 White` не цеплял внутреннее чёрное кольцо логотипа;
  4) Защита от сброса экрана блокировки при применении значков: в режиме «Только значки» Студия больше не включает принудительно `change_lockscreen_wallpaper_enable=1`, выставляет `Settings.Secure["apply_theme_type"]=2` (блокируя отправку `unlockId`/`applyUnlockStyle` в SystemUI из `ApplyThemeHelper.sendSuccessBroadcast`), отфильтровывает случайные `lockscreen/`/`wallpaper/` из импортированных архивов и сохраняет/восстанавливает ключи экрана блокировки через `LockscreenStateSnapshot`;
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.21 (142)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.21.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.21/OriginOS-Studio-Global-1.3.21.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
