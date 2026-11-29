# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta22 (build 222) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta22 (`global-beta`)

• [BETA 22 • Полное устранение чередования Roboto / моноширинного шрифта и срыва Фазы 1 на Global OriginOS] Удалён моноширинный системный шрифт `DroidSansMono.ttf` из промежуточного шага синхронизации (с автооткатом `VivoFont.ttf` при отмене); устранена 5-секундная блокировка Android 15/16 `ActivityStarter` за счёт бесшовного переключения карточек внутри открытого окна `com.bbk.theme` без промежуточного `BACK`; исправлена передача числового `packageId` слота-контейнера (под `uid 2000`), добавлены проверка маркера `.oos_stage_probe_` с резервным `contentOnlyMode` (`0x70`) и автоподтверждение диалога мобильной сети `Data usage alert` (`Download now`);
• [Индикатор версии в верхней шапке] На всех экранах Студии отображается актуальный бейдж `Global Beta • v1.4.0-beta22 (222)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta22.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b22/OriginOS-Studio-Global-Beta-1.4.0-beta22.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
