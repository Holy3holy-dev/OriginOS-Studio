[Русский](README.md) · [English](README.en.md)

# Origin Studio (OriginOS Studio)

[![Platform](https://img.shields.io/badge/vivo_%2F_iQOO-OriginOS_%26_Funtouch_OS-6D28D9)](#совместимость-и-поддержка)
[![Android](https://img.shields.io/badge/Android-8.1_--_17-10B981)](#совместимость-и-поддержка)
[![Root](https://img.shields.io/badge/Root-Не_требуется-0284C7)](#установка-и-быстрый-старт)
[![Languages](https://img.shields.io/badge/UI_4.0-12_языков_%C2%B7_120_Гц-F59E0B)](ROADMAP.md)
[![Telegram](https://img.shields.io/badge/Telegram-%40holy3holy-2AABEE?logo=telegram)](https://t.me/holy3holy)

Центр кастомизации смартфонов **vivo** и **iQOO** без root-прав: значки рабочего стола, полные темы `.itz`, импорт тем Xiaomi `.mtz`, системные кириллические шрифты `.ttf`/`.otf` и iOS Emoji, виджеты `1×1 → 4×4`, конструктор экрана блокировки / Always-On Display (AOD) и облачный каталог с полной оффлайн-автономностью.

---

## Скачать

Выберите актуальную сборку под регион прошивки вашего смартфона:

| Ветка | Версия | Прошивка | Ссылка |
| --- | --- | --- | --- |
| **CN Stable** | `v2.9.25` (build `139`) | Китайский OriginOS 4–7 (`com.bbk.theme` CN) | **[Скачать OriginOS-Studio-2.9.25.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/v2.9.25/OriginOS-Studio-2.9.25.apk)** |
| **CN Beta** | `v3.0.0-beta19` (build `202`) | Китайский OriginOS 4–7 (ранний тест) | **[Скачать OriginOS-Studio-3.0.0-beta19.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/v3.0.0-beta19/OriginOS-Studio-3.0.0-beta19.apk)** |
| **Global Stable** | `v1.3.33` (build `154`) | Global Funtouch OS / Global OriginOS | **[Скачать OriginOS-Studio-Global-1.3.33.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-v1.3.33/OriginOS-Studio-Global-1.3.33.apk)** |
| **Global Beta** | `v1.4.0-beta72` (build `272`) | Global Funtouch / OriginOS (экспериментальная) | **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta72.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b72/OriginOS-Studio-Global-Beta-1.4.0-beta72.apk)** |

- **[Все релизы и архив предыдущих версий (GitHub Releases)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases)**
- Установленные сборки автоматически получают обновления каталога тем, шрифтов, иконпаков, обоев и новых версий APK прямо внутри приложения.

> [!NOTE]
> **В финальном полевом тестировании — Origin Studio 4.0 Unified:** следующее поколение объединит CN и Global в **едином APK** (`Авто CN / Global / Safe Mode`), получит новый интерфейс **UI 4.0** (`120 Гц`, `4` темы включая AMOLED, `12` языков интерфейса) и встроенный раздел **Origin Lab** вместо отдельных Beta APK. Публикация в Releases состоится после завершения проверок на устройствах CN и Global. Подробности — в [ROADMAP.md](ROADMAP.md).

---

## Основные возможности

- **Значки и стили:** Material You (Monet), **Живое стекло Vivo** (7-й стиль с оптикой под виджеты и док), Жидкое стекло, Стекло iOS 26, AMOLED Глянец, Подушка (цвет с фоном), Nothing Dot Matrix и Полноцвет 1:1; выбор формы (OriginOS, круг, Apple iOS, One UI, Pixel, шестиугольник), настройка масштаба и точечная замена значков и подписей.
- **Темы (`.itz`) и импорт `.mtz`:** встроенный конструктор полных тем + умный импорт готовых тем `.itz`, архивов иконок и тем Xiaomi MIUI / HyperOS (`.mtz`).
- **Шрифты и эмодзи:** применение кириллических `.ttf` / `.otf` / `.ufont` без слёта и пробного периода + Apple iOS Emoji и каталог проверенных гарнитур.
- **Виджеты `1×1 → 4×4`:** часы, календарь, погода, нативный векторный плеер, батарея, монитор устройства, заметки, задачи, обратный отсчёт, стек виджетов, ярлыки приложений `1×1` и интеграция с **KWGT**.
- **Экран блокировки и AOD:** кастомные часы, шрифты, обои и виджеты блокировки / Always-On Display.
- **Резервное копирование (Backup v3):** экспорт и импорт настроек, пользовательских палитр и значков через JSON и ZIP + PNG.
- **Онлайн-каталог и оффлайн-работа:** облачный каталог обновляется без переустановки APK, а все базовые инструменты кастомизации работают **полностью без интернета**.

---

## Установка и быстрый старт

1. **Определите регион прошивки:**
   - Смартфон куплен в Китае (китайский OriginOS, CN-магазин тем) → **CN Stable** (`v2.9.25`) или **CN Beta**.
   - Смартфон с глобальной прошивкой (Global / EAC / РСТ, Funtouch OS или Global OriginOS) → **Global Stable** (`v1.3.33`) или **Global Beta**.
2. Установите APK и откройте раздел **Система**, чтобы выдать нужные разрешения (доступ к файлам тем, изменение системных настроек; для CN — опциональная служба автоприменения; для Global — Shizuku или встроенный локальный беспроводной режим).
3. На китайских прошивках с активным режимом **«Изолированное пространство»** в системном приложении «Безопасность» выведите Origin Studio из изоляции, чтобы отображался полный список установленных программ.

Полное руководство по установке, Shizuku, переносу настроек и частым вопросам — в **[INSTALL-GUIDE.md](INSTALL-GUIDE.md)**.

---

## Документация и ссылки

- **Подробная инструкция по установке и FAQ:** [INSTALL-GUIDE.md](INSTALL-GUIDE.md)
- **Таблица совместимости и матрица CN / Global:** [COMPATIBILITY.md](COMPATIBILITY.md)
- **Дорожная карта (Unified 4.0 и развитие):** [ROADMAP.md](ROADMAP.md)
- **OTA и JSON API каталога:** [JSON-API-COMPATIBILITY.md](JSON-API-COMPATIBILITY.md)
- **Сообщить об ошибке или предложить пресет в каталог:** [Создать Issue](../../issues/new/choose)
- **Telegram-канал автора (новости, темы, шрифты, чат):** [@holy3holy](https://t.me/holy3holy)
- **Поддержать разработку:** [DonationAlerts](https://www.donationalerts.com/r/holy3holy)
