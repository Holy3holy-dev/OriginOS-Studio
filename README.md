# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta38 (build 238) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta38 (`global-beta`)

• [BETA 38 • Виджеты 1-в-1 из китайской беты CN Beta 69: штатное размытие OriginOS 7 в покое + исправление отображения + 3 новых виджета!]
  1) Удалён флаг `vivo.support.material.widget=true` и отключена сторонняя отправка `setMaterial*`, которые конфликтовали со штатным размытием лаунчера OriginOS 7 в покое (оставляя стекло только при перетаскивании). Теперь виджеты работают точно как в китайской бете `2.7.0-beta69` — лаунчер OriginOS 7 сам накладывает живое размытие обоев в покое на стеклянную карточку (`Стекло`, `Акцент`, `Без фона` + плотность подложки 20%–100%, старый режим автоматически мигрирует в «Стекло»);
  2) Полностью исправлено отображение виджета «Часы и Восход (4×1)» и остальных часов: восстановлена эталонная разметка CN Beta 69 (`fitCenter`, `layout_weight=39`, `autoSizeMaxTextSize=58dp`, холст `960×176`, XML `250×62dp`) и убрано сжатие карточки под системным `TextClock` — цифры больше не выходят за края и совпадают с китайской бетой;
  3) Синхронизированы все 10 XML-размеров, обновлена разметка плеера (`FrameLayout`), добавлено мгновенное обновление заряда по тапу и обрезка длинных Bluetooth-имён в «Аккумуляторе (2×2)», а также добавлены 3 новых стеклянных виджета из CN Beta 69: «Монитор системы (4×2)», «Обратный отсчёт (2×2)» и «Список задач (4×2)» с `xxhdpi`-превью и настройкой по нажатию;
• [BETA 36] Чистый механизм добавления любого числа виджетов подряд без перезапуска Студии;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta38 (238)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta38.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b38/OriginOS-Studio-Global-Beta-1.4.0-beta38.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
