# OriginOS Studio (Global)

**Версия:** `1.3.16 (build 137) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.16 (`global`)

• [Исправлена системная смена шрифтов (.ttf / VF / Emoji) на Global OriginOS] Устранён сброс локальной карты `disassembleApplyItems` (`0x73 -> 0x72`) в `ResBasePreview.c0(ThemeItem)` при получении ответа `/v3/resource/details` (`style == null` вместо `"whole"` в `openLocalFontPreview`), из-за которого приложение Тем показывало тост `Applied` без реальной смены `VivoFont.ttf`; добавлены кольцевая ротация слотов шрифтов (`oos_font_ring_v2`), автообход закэшированных в БД слотов (`st == -3`) и неблокирующий `uiautomator` с поддержкой ручного нажатия `Apply`;
• [Отображение версии приложения сверху на всех экранах] В закреплённую верхнюю панель всех разделов Студии добавлен индикатор `Global • v1.3.16 (137)` для мгновенного определения версии на видео и скриншотах;
• [Включает все улучшения 1.3.15] Перекрас значков Google и `Gemini` (`bard`/`robin`) на `iQOO Z10R`, кристально-белые глифы и самовосстановление стеклянных тем `Super26`, максимальный размер `140%` (`234 px`), изолированный запуск оплаты `SberPay` и 100% английский перевод.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.16.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.16/OriginOS-Studio-Global-1.3.16.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
