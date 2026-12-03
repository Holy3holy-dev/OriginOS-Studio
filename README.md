# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta47 (build 247) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta47 (`global-beta`)

• [BETA 47 • Покраска иконки Студии, ручные точечные замены в импортированных .itz/.mtz, надёжный импульс Google-значков и расширенная диагностика!]
  1) Исправлен баг «Не могу покрасить икону Студии»: в `VivoThemePackager` разрешён канонический ключ активности `icons/rk.android.app.themedicons.activities.splash.LaunchActivity.png` (плюс все суффиксы и капсулы 2×1/1×2/2×2, при этом техническая `LaunchActivity2` остаётся 100% прозрачной для бейджа ярлыков) — теперь `VivoTheme.getAppIconDrawable` подхватывает иконку Студии с первого раза;
  2) Исправлены ручные точечные замены значков (`Точечная замена значков`) при активном импортированном `.itz`/`.mtz` и в гибридном режиме: `supplementImportedNestedZipInPlace`, `Bridge.extractCleanAppGlyphForPack` и `extractCleanColorSymbolForPack` теперь полностью уважают ручной выбор из любого APK-иконпака, фото, монограммы или стока, сбрасывают старый кэш покрытия и напоминают нажать «Применить»;
  3) Усилен нативный пайплайн перекраса 27 приложений Google на Global OriginOS 6/7: добавлена идемпотентная команда `pulse_google_tint` при возврате на рабочий стол (страхует от обрыва отсоединённого `setsid`-вотчдога в cgroup Android 16/17 и позднего сброса `themed_icon_enabled=0` из `com.bbk.theme`);
  4) Расширена «Диагностика прошивки»: добавлен блок `[6c]` (`FtBuild.getTierLevel()`, `VivoResourcesImpl.isSupportGlobalTheme()`, `VIGOUR_TIER1_GLOBAL_THEME`, все ключи `themed_icon_enabled`/`material_you_overlay_enable`/`theme_customization_overlay_packages`, проверка файлов `/data/bbkcore/theme/` и иконки `LaunchActivity.png`) и кнопка выгрузки APK лаунчера (`VivoLauncher_Dump_*.zip`);
• [BETA 46] Ползунок размера масштабирует импортированные `.itz`/`.mtz` и APK-иконпаки, расширены системные алиасы Vivo, улучшены силуэты игр/МЭШ;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta47 (247)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta47.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b47/OriginOS-Studio-Global-Beta-1.4.0-beta47.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
