# Origin Studio (OriginOS Studio)

[![Platform](https://img.shields.io/badge/Vivo_%2F_iQOO-OriginOS_%26_Funtouch_OS-6D28D9)](#совместимость)
[![Android](https://img.shields.io/badge/Android-8.1_--_17-10B981)](#совместимость)
[![Root](https://img.shields.io/badge/Root-Не_требуется-0284C7)](#установка-и-выбор-версии)
[![Telegram](https://img.shields.io/badge/Telegram-%40holy3holy-2AABEE?logo=telegram)](https://t.me/holy3holy)

Центр кастомизации смартфонов **vivo** и **iQOO** без root-прав: значки, полные темы `.itz`, импорт тем Xiaomi `.mtz`, системные кириллические шрифты `.ttf`/`.otf`, домашние виджеты, экран блокировки, Always-On Display (AOD) и облачный каталог.

---

## Скачать

Выберите сборку под регион прошивки вашего смартфона:

| Ветка | Версия | Прошивка | Ссылка |
| --- | --- | --- | --- |
| **CN Stable** | `v2.9.25` (build `139`) | Китайский OriginOS 4–7 (`com.bbk.theme` CN) | **[Скачать OriginOS-Studio-2.9.25.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/v2.9.25/OriginOS-Studio-2.9.25.apk)** |
| **CN Beta** | `v3.0.0-beta19` (build `202`) | Китайский OriginOS 4–7 (ранний тест) | **[Скачать OriginOS-Studio-3.0.0-beta19.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/v3.0.0-beta19/OriginOS-Studio-3.0.0-beta19.apk)** |
| **Global Stable** | `v1.3.33` (build `154`) | Global Funtouch OS / Global OriginOS | **[Скачать OriginOS-Studio-Global-1.3.33.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.33/OriginOS-Studio-Global-1.3.33.apk)** |
| **Global Beta** | `v1.4.0-beta72` (build `272`) | Global Funtouch / OriginOS (экспериментальная) | **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta72.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b72/OriginOS-Studio-Global-Beta-1.4.0-beta72.apk)** |

- **[Все релизы и архив предыдущих версий (GitHub Releases)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- Все актуальные сборки автоматически получают новые темы, шрифты, иконпаки, обои и OTA-обновления прямо внутри приложения.

> [!NOTE]
> **В разработке — Origin Studio 4.0 Unified:** следующее поколение приложения объединит CN и Global в **одной APK** с автоматическим определением прошивки, безопасным режимом совместимости и встроенным разделом **Origin Lab** (вместо отдельных Beta APK). Подробности — в [ROADMAP.md](ROADMAP.md).

---

## Основные возможности

- **Значки и стили:** Material You (Monet), Жидкое стекло, Стекло iOS 26, AMOLED Глянец, Подушка (цвет с фоном), Nothing Dot Matrix и Полноцвет 1:1; выбор формы (OriginOS, круг, Apple iOS, One UI, Pixel, шестиугольник), настройка масштаба и точечная замена значков приложений.
- **Темы (`.itz`) и импорт `.mtz`:** встроенный конструктор полных тем + умный импорт готовых тем `.itz`, архивов иконок и тем Xiaomi MIUI / HyperOS (`.mtz`).
- **Шрифты и эмодзи:** применение кириллических `.ttf` / `.otf` / `.ufont` без слёта и пробного периода + iOS emoji и каталог из десятков проверенных гарнитур.
- **Виджеты 1×1→4×4:** часы, календарь, погода, плеер, батарея, монитор устройства, заметки, задачи, обратный отсчёт, стек виджетов, чистые ярлыки-виджеты приложений 1×1 и интеграция с **KWGT**.
- **Экран блокировки и AOD:** кастомные часы, шрифты, обои и виджеты блокировки / Always-On Display.
- **Онлайн-каталог и оффлайн-работа:** облачный каталог обновляется без переустановки APK, а все базовые инструменты кастомизации работают **полностью без интернета**.

---

## Установка и выбор версии

1. **Как узнать свою ветку:**
   - Смартфон куплен в Китае (китайский OriginOS, встроенный CN-магазин тем) → **CN Stable** (`v2.9.25`) или **CN Beta**.
   - Смартфон с глобальной прошивкой (Global / EAC / РСТ, Funtouch OS или Global OriginOS) → **Global Stable** (`v1.3.33`) или **Global Beta**.
2. Установите APK и откройте вкладку **Система** внутри приложения, чтобы выдать нужные системные разрешения (доступ к файлам тем, изменение системных настроек; на Global — Shizuku или встроенный локальный беспроводной режим).
3. На прошивках с активным режимом **«Изолированное пространство»** (в «Безопасности») выведите приложение из изоляции, чтобы оно видело установленные приложения и иконпаки.

---

## Документация и ссылки

- **Таблица совместимости и известные ограничения:** [COMPATIBILITY.md](COMPATIBILITY.md)
- **Дорожная карта (Unified 4.0 и развитие):** [ROADMAP.md](ROADMAP.md)
- **OTA и JSON API каталога:** [JSON-API-COMPATIBILITY.md](JSON-API-COMPATIBILITY.md)
- **Сообщить об ошибке или предложить пресет в каталог:** [Создать Issue](../../issues/new/choose)
- **Telegram-канал автора (новости, темы, шрифты, чат):** [@holy3holy](https://t.me/holy3holy)
- **Поддержать разработку:** [DonationAlerts](https://www.donationalerts.com/r/holy3holy)
