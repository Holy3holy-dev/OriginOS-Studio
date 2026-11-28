# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta18 (build 218) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta18 (`global-beta`)

• [BETA 18 • Идеальные полупрозрачные стеклянные темы Xiaomi .mtz / Vivo .itz без белых квадратов] Устранён баг (на примере темы Super26 и любых стеклянных паков), из-за которого непокрытые приложения и значки Google превращались в глухие белые квадраты: сохраняется реальный альфа-канал стекла с хрустальным ободком, отсекаются шаблонные белые подложки #FFFFFF и сплошные белые маски MIUI, а глифы на прозрачном стекле остаются светлыми и читаемыми;
• [BETA 18 • Исправлен мгновенный запуск перекрашенного ярлыка SberPay и банковских диплинков] Устранена блокировка Android 15 Background Activity Launch в StudioShortcutProxyActivity и потеря замаскированных URI из dumpsys shortcut (dat=sberbankonline:...): добавлено автоматическое восстановление проверенного диплинка SberPay и экранной Activity бесконтактной оплаты (включая уже закреплённые на рабочем столе ярлыки);
• [Из BETA 17 • Покраска Gemini / Переводчика / Authenticator + исправленный умный импорт .mtz] Сохранены все исправления точного списка 27 пакетов VivoTheme и разделения requestCode 8111.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta18.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b18/OriginOS-Studio-Global-Beta-1.4.0-beta18.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
