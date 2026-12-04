# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta54 (build 254) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta54 (`global-beta`)

• [BETA 54 • Фикс установки шрифтов на Android 16/17 (iQOO I2304), фикс иконки Студии в Nothing Dot Matrix и 1-таповый перекрас Google на OriginOS 7!]
  1) Установка шрифтов на Android 16 / 17 (репорт ALOK, `iQOO I2304`, `com.bbk.theme 24.1.0.2`):
     • в `copyStageFontDirViaThemeContentOnly` убран ложный обрыв через ~1.3 с (`a >= 5` до появления окна Тем при `CONFIG_FONT`-перезапуске после сброса `iekie Andrfont.ttf`), добавлено ожидание окна поверх 5-секундного `STOP_APP_SWITCHES` и автоматический откат с `ResPreviewLocal` на `ResPreviewOnline`;
     • в `waitAndConfirmFontApplyUiWithStatus`, `applyFontViaCleanCandidatesWithRetry` и `apply_icons` добавлена единая политика `shouldFallbackFromLocalPreviewToOnline`: явный уход пользователя из Тем (`-5`) не перекидывает в другие экраны, а сбой/самозакрытие/таймаут `ResPreviewLocal` (`-6/-4/-2/0`) мгновенно откатывается на `ResPreviewOnline`;
     • Фаза 1 распаковки шрифта-контейнера (`openRegisteredCarrierFontPreviewWithMode`) переведена на оффлайн-приоритет `ResPreviewLocal` с мгновенным авто-откатом на `ResPreviewOnline` (защита от «Нет ресурсов» при VPN и на редких прошивках);
  2) Иконка `OriginOS Studio` и `Nothing Dot Matrix` (репорт Евгения, `Vivo X500 Pro`):
     • при активном `Nothing Dot Matrix` приложения с ручной заменой символа (как `OriginOS Studio` с выбранным символом из другого пака) теперь рендерятся своим символом в стиле `Nothing Dot Matrix`, а не проваливаются в остаточное стекло `iOS 26 Glass`;
     • отключён стеклянный ободок `rim` и стеклянные Часы/Календарь поверх `Nothing Dot Matrix`, а выбор `Nothing Dot Matrix` сбрасывает остаточный стеклянный стиль;
  3) 27 значков Google на OriginOS 7 / Android 17 (`Vivo X500 Pro V2621_RU`):
     • приложение «Темы» Vivo (`ApplyServiceImpl.setDefaultIconMode`) при каждой смене пака сбрасывает `themed_icon_enabled = 0`, а Android 17 блокирует его автозапись (`IAE(restricted-sys-key)`);
     • добавлена поддержка нативного экрана `LaunchColorStyleSettings` (`com.android.launcher3`) в `openVivoSystemColorSettings`, а при блокировке на Android 17 Студия сразу показывает понятный одношаговый переход прямо к переключателю «Применять цвет к значкам»;
• [BETA 53] 100% оффлайн `ResPreviewLocal` без чёрного экрана «Нет ресурсов» при VPN / оффлайне / непринятом соглашении;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta54 (254)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta54.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b54/OriginOS-Studio-Global-Beta-1.4.0-beta54.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
