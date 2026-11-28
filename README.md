# OriginOS Studio (Global)

**Версия:** `1.3.14 (build 135) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.14 (`global`)

• [Светлые 3D-глифы в стеклянных темах Super26 / Xiaomi .mtz и библиотека импортированных наборов] Устранён баг, из-за которого чёрный объектив камеры или отверстие шестерёнки в центре 3D-иконок сбивали анализатор пака на тёмно-серый цвет (#383B42) для непокрытых приложений и Google G; добавлена поддержка вложенных модулей `icons` Xiaomi .mtz с первым файлом `theme_values.xml` и постоянная библиотека импортированных наборов в окне «Выбор пакета иконок» (свободное переключение между паками и возврат без потери прозрачности);
• [Подлинный запуск перекрашенного ярлыка SberPay без ошибки «По ссылке ничего не нашлось»] Удалена подстановка синтетических URI, вызывавших ошибку роутинга СберБанка; запуск замаскированных ярлыков переведён на системный `ShortcutService` (`LauncherApps.startShortcut` / `getShortcutIntent`) с разрешением Background Activity Launch для Android 14–16 и автопоиском актуального ID ярлыка;
• [Кастомные иконки и перекрас обновлённого Google Gemini и Chrome Beta] Добавлены актуальные системные алиасы для нового Google Gemini (`Robin` / `BardEntryPointActivity`) и каналов `Chrome Beta / Dev / Canary`, а в тёмных карточных APK-иконпаках у непокрытых приложений автоматически очищается белая адаптивная подложка;
• [Полный улучшенный английский перевод интерфейса (EN)] Полностью переведён и вычитан весь интерфейс приложения, включая все карточки, диалоги, тосты, пресеты и уведомления.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.14.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.14/OriginOS-Studio-Global-1.3.14.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
