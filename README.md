# OriginOS Studio (Global)

**Версия:** `1.3.32 (build 153) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.32 (`global`)

• [v1.3.32 • Исправление перекраса иконок Google на Global (Android 15/16/17)!]
  1) Портирован усиленный Android 16/17-контур синхронизации Google из Beta: 4-канальная проверка записи настроек (включая прямой Binder IPC с AttributionSource), команда `pulse_google_tint` и авто-фолбэк через системный экран «Цвет и стиль» при блокировке записи;
  2) Исправлены сбои перекраса Monet: строгая проверка `color_source=preset` в системном JSON, пауза 450 мс до фронта `0→1` для пересборки RRO-оверлея SystemUI, отложенный импульс при возврате на рабочий стол и точный расчёт дневного цвета глифа (`system_neutral2_700`, `n2Chroma`);
  3) Сохранена чистая архитектура стабильной Global-ветки и встроенный тумблер авто-перекраса Google;
• [v1.3.31] Непрерывное пакетное добавление виджетов 1×1→4×4 без Shizuku, плавный ресайз 2×1..4×4 и кнопка поддержки проекта (`DonationAlerts`);
• [Индикатор версии] В верхней шапке отображается `Global • v1.3.32 (153)`.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.32.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.32/OriginOS-Studio-Global-1.3.32.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
