# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta21 (build 221) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta21 (`global-beta`)

• [BETA 21 • Исправлена системная смена шрифтов (.ttf / VF / Emoji) на Global OriginOS] Устранён сброс локальной карты `disassembleApplyItems` (`0x73 -> 0x72`) в `ResBasePreview.c0(ThemeItem)` при приходе ответа `/v3/resource/details` (`style == null` вместо `"whole"` в `openLocalFontPreview`), из-за которого в приложении Тем всплывал тост `Applied` без реальной смены `VivoFont.ttf`; добавлены кольцевая ротация слотов шрифтов (`oos_font_ring_v2`), автообход закэшированных в БД слотов (`st == -3`) и неблокирующий `uiautomator` с поддержкой ручного нажатия `Apply`;
• [BETA 21 • Отображение точной версии и канала сборки в верхней шапке на всех экранах] В закреплённую верхнюю панель всех разделов Студии добавлен индикатор `Global Beta • v1.4.0-beta21 (221)` для мгновенной идентификации версии на видеозаписях и скриншотах;
• [Включает все улучшения BETA 20] Перекрас Google и `Gemini` (`bard`/`robin`) на `iQOO Z10R`, кристально-белые глифы и самовосстановление стеклянных тем `Super26`, крупный масштаб `140%` (`234 px`), изолированный запуск оплаты `SberPay` и 100% английская локализация.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta21.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b21/OriginOS-Studio-Global-Beta-1.4.0-beta21.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
