# OriginOS Studio (Global Beta)

**Версия:** `1.4.0-beta39 (build 239) • ветка global-beta • targetSdk 35 (Android 15) • RU / EN`  
**Пакет:** `rk.android.app.themedicons.vivo.global.beta` (устанавливается параллельно со стабильной Global и CN версиями)  
**Автор:** [H3H • Telegram: @holy3holy](https://t.me/holy3holy)  
**Платформа:** Vivo / iQOO — Global OriginOS 5 / 6 / 7 & Funtouch OS 14–15 (Android 14–17)

---

## Что тестируем в 1.4.0-beta39 (`global-beta`)

• [BETA 39 • Возврат и починка Живого аппаратного стекла OriginOS 7 В ПОКОЕ (WORKSPACE) на Global V2514 поверх исправленных 13 виджетов!]
  1) Найдена и устранена точная первопричина, почему в beta37 живое стекло работало при перетаскивании, но пропадало в покое: в `VivoViewImpl` режим `contentType=1` отключает `LayerRecorder` (`mNeedLayerRecorder=false`) и размывает только слои внутри окна лаунчера, а глобальный `BBKLauncher2` (в отличие от CN) не переключает `contentType` сам. Теперь `OriginLiveGlassHelper` отправляет полную эталонную цепочку глобального `BBKLauncher2` (`n6/gda`) и штатного `TimeManager` (`v0.a.c`): `clearMaterial` -> `setMaterial(style=0, contentType=2 [mNeedLayerRecorder=true])` -> `setMaterialForceUpdateBg(false)` -> `setMaterialGroupID(3)` -> `enableMaterialG2Style(true)` -> `setMaterialCustomized` -> `chooseMaterialBlurIteration(2)` -> `setMaterialCornerRadius` -> `setGlassEffectCustomized` -> `setGlassEffectInnerStrokeLight` (световой контур края);
  2) Возвращена кнопка «Живое стекло» в оформлении виджетов, 4 различимых профиля (`OriginOS 7`, `Сильное`, `Мягкое`, `Чистое`), 4 переключателя режима захвата слоя (`Стол CT=2` по умолчанию, `Смеш. CT=3`, `Окно+Слой CT=4`, `Локал. CT=1`), строка диагностики и тумблер «Живое стекло 1×1 (OriginOS 7)»;
  3) Возвращены метаданные `vivo.support.material.widget=true` и поддержка живого стекла для ВСЕХ 13 виджетов (включая новые «Монитор системы», «Обратный отсчёт» и «Список задач»), полностью сохранив исправленную вёрстку и `xxhdpi`-превью из beta38, а при выходе из режима «Живое стекло» материал чисто снимается через `clearMaterial`;
• [BETA 38] Полностью исправленная вёрстка «Часы и Восход (4×1)», «Аккумулятор (2×2)», «Плеер (4×2)» и 3 новых виджета CN Beta 69;
• [Индикатор версии] В верхней шапке отображается `Global Beta • v1.4.0-beta39 (239)`.

---

## Скачать Beta

- **[Универсальная ссылка (всегда последняя Global Beta APK)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-latest/OriginOS-Studio-Global-Beta.apk)**
- **[Страница релиза Global Beta (`global-beta-latest`)](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/tag/global-beta-latest)**
- **[Скачать OriginOS-Studio-Global-Beta-1.4.0-beta39.apk](https://github.com/Holy3holy-dev/OriginOS-Studio/releases/download/global-beta-v1.4.0-b39/OriginOS-Studio-Global-Beta-1.4.0-beta39.apk)**
- **[Стабильная ветка Global](https://github.com/Holy3holy-dev/OriginOS-Studio/tree/global)**

---

## Канал автообновления (OTA Global Beta)

- **Манифест обновлений Global Beta:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/update.json`
- **Облачный каталог ресурсов:** `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/global-beta/catalog.json`
