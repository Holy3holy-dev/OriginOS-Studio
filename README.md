# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta20 (build 220) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta20 (`global-beta`)

• [BETA 20 • Восстановлен перекрас Google и капсулы 2×1 YouTube на iQOO Z10R + Google Gemini] Восстановлена активация системного RRO палитры Vivo (`theme_custom_system_color_mode = 2` + `theme_custom_primary_color`) даже после сброса на стандартную тему, сэмплирование бело-серых APK-иконпаков (`MONOCHROMATIC`) и одиночный чистый импульс `0 -> 1` без конкурирующих таймеров; исправлена покраска значка и капсул Google Gemini (`bard` и активности `robin` внутри Google App) во всех режимах включая Гибридный режим Beta;
• [BETA 20 • Кристально-белые глифы и самовосстановление стеклянных тем Super26 (.mtz / .itz)] На полупрозрачном стекле глифы непокрытых приложений и Google G всегда рендерятся ярко-белыми (`Tone 96`), а ранее сохранённые в библиотеке стеклянные паки автоматически очищаются от старых тёмно-серых фоллбэков и сохраняют прозрачность при любых переключениях между наборами;
• [BETA 20 • Крупный максимальный размер 140% (234 px) без потери антиалиасинг-кромки] На масштабе 140% возвращён полный диаметр значков `234 px` (с сохранением чистого поля 3 px от краёв холста `240×240`, чтобы не возникали «огрызки» и баг скругления при сворачивании);
• [BETA 20 • Штатная работа ярлыка бесконтактной оплаты SberPay] Прокси-активность переведена в полностью изолированную задачу (`singleInstance` + `taskAffinity=""`, окно Студии больше никогда не всплывает при оплате), а демон `uid 2000` извлекает подлинный `Intent` ярлыка со всеми экстрами банка и запускает экран оплаты напрямую без блокировок BAL;
• [BETA 20 • Полный английский перевод всего приложения] Переведены все 190 всплывающих уведомлений, диалоги, уведомления беспроводной отладки, карточки онлайн-каталога и виджеты.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta20.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b20/OriginOS-Studio-Global-Beta-1.4.0-beta20.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
