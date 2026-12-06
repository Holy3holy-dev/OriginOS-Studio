# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta70 (build 270) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta70 (`global-beta`)

• [BETA 70 • 1-в-1 паритет живых 1×1→4×4 стеклянных иконок со статичными в доке и папках!]
  1) Габариты и пропорции 1-в-1: базовый размер 1×1 живой плитки приведён к 54 dp (без раздутия от iconScale) при уважении ручного выбора размера, а пропорция глифа выровнена до 55%/58% (вместо 71–77%) с учётом масштаба глифов Студии;
  2) Объёмный 3D-глиф iOS 26: вместо плоского рисунка на живых 1×1 и растянутых 2×1..4×4 кнопках используется нативный рельефный рендер с фаской, тенью и диагональным бликом (`drawIos26GlassGlyph3D`);
  3) Чистая нативная G2-оптика и скругление: формула углов `SHAPE_VIVO_CUSTOM` выровнена с `Bridge` (`14%..50%`, `SHAPE_IOS/ONEUI` = `26%`), добавлена двухслойная ночная маска тонировки (`maskFusion1=2` + `maskColor2`) и усилен нативный G2-блик кромки (`0.58/0.65`, `rotation=0.785`, `strokeWidth=4`) без конфликтующих контуров в bitmap;
• [BETA 69] Изолированная аппаратная группа живого стекла 307, потолки радиуса 24/30 dp при ресайзе 1×1→4×4, непрерывная пакетная очередь виджетов без Shizuku и кнопка поддержки проекта (`DonationAlerts`);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta70 (270)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta70.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b70/OriginOS-Studio-Global-Beta-1.4.0-beta70.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
