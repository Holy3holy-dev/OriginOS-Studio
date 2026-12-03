# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta37 (build 237) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta37 (`global-beta`)

• [BETA 37 • Реальное включение «Живого стекла» на Global OriginOS 7 / Android 17 + исправление «Часы и Восход»!]
  1) Исправлена главная причина, из-за которой Живое стекло не включалось в покое и профили ничего не меняли: на Android 17 с targetSdk 35 проверка @hide-аннотации `RemotableViewMethod` и флага `launcher_widget_support_blur=0` отключала отправку `setMaterial*`. Теперь OriginOS 7+ детектируется напрямую, отправляется чистая проверенная на железе 4-командная цепочка `d-origin`, а профили (OriginOS 7 / Сильное / Мягкое / Чистое) применяются на лету через `partiallyUpdateAppWidget` без сброса оптики;
  2) В статусной строке под профилями добавлена живая телеметрия `[refl=..., os7=..., blur=...]`;
  3) Исправлен виджет «Часы и Восход (4×1)»: `image_back` переведён на `fitXY`, добавлены отступы и `autoSizeMaxTextSize=42dp` у `TextClock`, а пропорции холста увеличены до `960×220` — цифры больше не выходят за пределы карточки!
• [BETA 36] Чистый механизм добавления любого числа виджетов подряд из CN Beta 69 + 10 чётких `xxhdpi` PNG-превью;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta37 (237)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta37.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b37/OriginOS-Studio-Global-Beta-1.4.0-beta37.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
