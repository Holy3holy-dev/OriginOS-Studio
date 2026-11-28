# OriginOS Studio (Global)

**Версия:** `1.3.15 (build 136) • ветка global • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global` (устанавливается параллельно с китайской версией)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что нового в 1.3.15 (`global`)

• [Перекрас значков Google и капсул YouTube 2×1 на iQOO Z10R + обновлённый Google Gemini] Устранён сброс системного режима палитры после возврата со стандартной темы Vivo (`theme_custom_system_color_mode=2`), очищены растровые PNG 27 защищённых пакетов Google в архивах `.itz` (включая капсулы `2x1/1x2/2x2`), устранён повторный сброс `themed_icon_enabled`, добавлено цветовое сэмплирование светлых APK-иконпаков и поддержка обоих вариантов иконки Google Gemini (`bard` и `robin` внутри приложения Google);
• [Кристально-белые глифы и самоисцеление прозрачных стеклянных тем Super26 / Xiaomi .mtz] Непокрытые приложения в полупрозрачных стеклянных паках теперь всегда получают чистый белый глиф (`Tone 96`) на матовом стекле, а переключение между паками в библиотеке автоматически очищает старые тёмно-серые фоллбэки и сохраняет прозрачность стекла;
• [Возвращён крупный максимальный размер значков на 140% (`234 px`)] Увеличен полезный диаметр значков на масштабе `140%` до `234 px` на холсте `240×240` с сохранением антиалиасинг-поля по краям без плоских срезов и артефактов анимации сворачивания;
• [Штатная работа перекрашенного ярлыка оплаты SberPay с первого нажатия] Изолирована прокси-активность ярлыков (`singleInstance` + `taskAffinity=""`, исключающая всплытие окна Студии из фона), а запуск бесконтактной оплаты СберБанка извлекает подлинный системный `Intent` ярлыка через `LauncherApps` / `PendingIntent`;
• [100% английская локализация всего приложения (EN)] Полностью переведены все 176 всплывающих уведомлений (тостов), системные диалоги, уведомления беспроводной отладки, карточки онлайн-каталога (с двуязычным поиском) и виджеты.

---

## Скачать

- **[Универсальная ссылка (всегда последняя версия Global APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-latest/OriginOS-Studio-Global.apk)**
- **[Актуальное описание Global (`global-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-latest)**
- **[Скачать OriginOS-Studio-Global-1.3.15.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.15/OriginOS-Studio-Global-1.3.15.apk)**
- **[Все релизы на GitHub](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- **[Telegram-канал H3H](https://t.me/holy3holy)**

---

## Канал автообновления (OTA Global)

- **Манифест обновлений Global:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global/catalog.json`
