# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta61 (build 261) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta61 (`global-beta`)

• [BETA 61 • Установка тем с 1 нажатия, единый цвет глифов в Жидком стекле и сохранение импортированных паков (.itz/.mtz) при смене стиля!]
  1) Применение тем с 1 раза вместо повторных нажатий (`ShizukuVivoThemeHelper`): при незавершённом применении (`uiState == 0`, когда пользователь не сворачивал окно) установщик автоматически переходит к следующему свежему носителю внутри той же сессии, а история ротации слотов теперь работает по принципу настоящего LRU (`LinkedHashSet`), исключая залипание на одном сбойном слоте (`100001200`).
  2) Идеально единый цвет символов в стиле «Жидкое стекло OriginOS»: исправлена причина, из-за которой системные и Google значки (`theme_values.xml`) выбеливались в нейтрально-белый, тогда как сторонние приложения (`icons/*.png`) были цветными. Теперь оба слоя синхронно используют единый тон палитры `ensureAmoledReadableForeground`.
  3) Сохранение импортированного пака (`OneYou_Adaptive.itz` и др.) при смене стиля: переключение на Жидкое стекло, AMOLED, Material You или Цвет с фоном больше не сбрасывает выбранный `.itz`-набор на стоковые иконки, а перекрашивает именно символы из импортированного пака.
• [BETA 60] Улучшенный CN-движок перекраса глифов и истинно чёрный `#000000` AMOLED из CN `2.9.15`;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta61 (261)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta61.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b61/OriginOS-Studio-Global-Beta-1.4.0-beta61.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
