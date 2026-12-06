# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta69 (build 269) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta69 (`global-beta`)

• [BETA 69 • Изоляция расцветки Живого стекла (группа 307), ресайз 1×1→4×4 и пакетная очередь без Shizuku!]
  1) Фикс расцветки Живого стекла: тонированные иконки-виджеты 1×1→4×4 вынесены в изолированную аппаратную группу 307 (системные часы, батарея и информационные виджеты в группе 3 больше не перекрашиваются, а цвет иконок не сбрасывается каждую минуту при тике часов);
  2) Фикс преломления и блика при растягивании (2×1, 4×1, 1×2, 2×2, 4×4): ограничены потолки радиуса (24dp / 30dp) и добавлена повторная инициализация оптического стекла после смены размера виджета;
  3) Рабочее пакетное добавление без Shizuku: после подтверждения виджета витрина лаунчера переоткрывается через 550 мс уже для следующего из очереди без отката + добавлена автозащита очереди от срыва и заметный пульт-уведомление;
• [BETA 68] Осевые альфа-якоря закрытия, SPRITZ DCE6F6 для iOS 26 и SberPay 1×1 без бейджа;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta69 (269)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta69.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b69/OriginOS-Studio-Global-Beta-1.4.0-beta69.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
