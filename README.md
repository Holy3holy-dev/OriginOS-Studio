# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta56 (build 256) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta56 (`global-beta`)

• [BETA 56 • Живой фикс автопокраски 27 значков Google и автонажатия «Применить» на OriginOS 6/7 (подтверждено на iQOO I2505_RU)!]
  1) Устранена главная причина сбоя `uiThemedOk=false` и зависаний автоприменения (`ShizukuVivoThemeHelper.dumpUiHierarchySafe`):
     • живой замер на `iQOO I2505_RU` (`OriginOS 6 / Android 16`) показал, что `uiautomator dump` выполняется **2328–2459 мс**, тогда как прежний жёсткий таймаут был **1800 мс** — каждый дамп убивался до завершения, из-за чего не нажимались ни кнопка «Применить» в «Темах», ни переключатели `LaunchColorStyleSettings`!
     • таймаут `UI_DUMP_TIMEOUT_MS` увеличен до **5000 мс** (быстрые устройства по-прежнему завершают дамп мгновенно без ожидания), а запуск `uiautomator` переведён на чистый `newCleanProcessBuilder` без унаследованного `CLASSPATH`;
  2) Усилена автоматика `enableThemedIconViaSystemColorUiIfBlocked()` (`LaunchColorStyleSettings`):
     • строгая проверка `rc == 0` (код `100 = START_SWITCHES_CANCELED` после `KEYCODE_BACK` теперь сразу вызывает запасной `am start`), повторный запуск поверх 5-секундного `STOP_APP_SWITCHES` и пауза `750 мс` после включения `system_color_change_switch` для гарантированного раскрытия блока `icon_follow_system_color_switch`;
  3) Исключена скрытая блокировка Google старым префом (`GlobalOriginDirectApplier.shouldTintGoogleIconsInItzMode`):
     • после удаления отдельного пункта Google из UI старое значение `KEY_GOOGLE_AUTO_TINT=false` из прежних сборок больше не может незаметно отключать покраску 27 значков Google при выборе любого цветного/стеклянного/тёмного стиля или стороннего иконпака;
• [BETA 55] Автоматическая покраска 27 значков Google сразу вместе с паком через штатный `LaunchColorStyleSettings` (без отдельного пункта и всплывающих диалогов);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta56 (256)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta56.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b56/OriginOS-Studio-Global-Beta-1.4.0-beta56.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
