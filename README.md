# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta72 (build 272) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta72 (`global-beta`)

• [BETA 72 • Сложные иконки (Дуотон/Гравюра), «Стек виджетов • Студия» и фиксы живых виджетов 1×1..4×4!]
  1) Конвейер сложных и игровых иконок: 3-тоновый HCT-дуотон с авто-инверсией светлых плиток в тёмной теме, BFS-вырезка однотонного фона, единый классификатор растра, 5 режимов (`Дуотон`, `Дуотон в рамке`, `Цвет в рамке`, `Оригинал`, `Гравюра`) в настройках формы и 5 живых мини-превью в диалоге редактирования;
  2) Защита асимметричных маскотов (симметрия 4 углов в `stripOuterUniformPlateBorder`, порог `0.95f` в `isOpaqueBoxyLayer`, проверка `fgHasBoxyPlate`);
  3) Новый виджет «Стек виджетов • Студия» (`2×2 → 4×2`): карусель из 12 встроенных виджетов Студии + любых приложений с редактором состава `MODE_STACK` и живым обновлением статуса/медиа без `<View>` в RemoteViews;
  4) Хотфиксы живых виджетов `1×1..4×4`: адаптивная рефракция стекла (`computeAdaptiveRefractionParams`), порог G2-оптики `0.45f` для круглых плиток и капсул, капсульные радиусы `2×1..4×4`, отмена settle-таймеров, угловые альфа-якоря `stampLauncherAlphaRateAnchors`, удаление `clipToOutline` с tile и 47 EN-переводов в точном словаре `EXACT`;
• [BETA 71] Исправлен перекрас иконок Google при быстрой смене палитр (`color_source` валидация, пауза 450 мс до `0→1`, `n2Chroma`);
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta72 (272)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta72.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b72/OriginOS-Studio-Global-Beta-1.4.0-beta72.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
