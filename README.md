# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta65 (build 265) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta65 (`global-beta`)

• [BETA 65 • Полноценная кастомизация экрана блокировки (виджеты KWGT, виджеты Студии, своё фото) с изолированным применением!]
  1) Реализован автономный генератор экрана блокировки `VivoLockscreenEngine` и интерактивный конструктор `LockscreenStudioDialog`: 5 стилей часов (Штатные, Крупный Origin, Жидкое стекло, 2 этажа, KWGT пресет), наложение любого из 9 встроенных виджетов Студии, `.kwgt` или своего фото/PNG-стикера, управление координатами X/Y, масштабом и фоном.
  2) В `ShizukuVivoThemeHelper` и `GlobalOriginDirectApplier` добавлен 100% изолированный канал `apply_lockscreen` (`category = 5`, перехват носителем с `lock_id = -13` без `updateThemeConfig`): кастомная блокировка применяется напрямую без сброса темы, ярких значков, системного шрифта и Always-On Display.
  3) Карточка «🔒 Экран блокировки» добавлена на главный экран Студии, во вкладку «Виджеты» и в действия над `.kwgt` в Каталоге; в пресете AOD `aod_stacked_amber` скорректирован отступ Y (`58 → 68`).
• [BETA 64] Автономный OLED-редактор Always-On Display (`VivoAodEngine`) + 8 встроенных пресетов + изолированный `apply_aod`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta65 (265)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta65.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b65/OriginOS-Studio-Global-Beta-1.4.0-beta65.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
