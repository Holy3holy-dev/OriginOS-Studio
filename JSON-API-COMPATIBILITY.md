# OTA-обновления и JSON API каталога (`update.json` и `catalog.json`)

[← Назад к README](README.md) · [Дорожная карта](ROADMAP.md)

Публичный репозиторий `Holy3holy-dev/OriginOS-Studio` является источником онлайн-каталога, облачных профилей совместимости, ленты Сообщества и OTA-обновлений приложения.

## Активные каналы

Базовый адрес raw-файлов: `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/<branch>/`  
(Также поддерживается резервная выдача через `cdn.jsdelivr.net` без изменения формата JSON.)

| Ветка (`<branch>`) | Назначение | Манифест обновлений | Манифест каталога |
| --- | --- | --- | --- |
| `main` | **OriginOS Studio 4.0 Unified (CN + Global)** и CN Stable | `main/update.json` | `main/catalog.json` |
| `beta` | Legacy-канал миграции CN Beta → `4.0 Unified` | `beta/update.json` | `beta/catalog.json` |
| `global` | Legacy-канал миграции Global Stable → `4.0 Unified` | `global/update.json` | `global/catalog.json` |
| `global-beta` | Legacy-канал миграции Global Beta → `4.0 Unified` | `global-beta/update.json` | `global-beta/catalog.json` |

Для обратной совместимости со старыми сборками (`2.x` и `1.x`) в ветках сохраняются зеркальные файлы `origin_studio_update.json` и `origin_studio_catalog.json`.

## Правила публикации и обратной совместимости

- Крупные бинарные APK-файлы новых сборок размещаются исключительно в **GitHub Releases**, а в `update.json` передаются `versionCode`, `versionName`, `apkUrl`, `apkSizeBytes`, `catalogUrl` и `changelog`.
- Элементы каталога в `catalog.json` используют поля `id`, `kind` (`theme`, `iconpack`, `font`, `wallpaper`, `kwgt`, `aod`, `charge`), `title`, `subtitle`, `author`, `previewUrl`, `downloadUrl`, `sizeBytes` и метаданные стиля.
- Существующие URL веток `main`, `beta`, `global`, `global-beta` и структура JSON сохраняются при обновлении до **4.0 Unified**, чтобы пользователи всех прошлых сборок без сбоев получали уведомления о переходе на единое приложение и доступ к каталогу.

## Дополнительные JSON-файлы в корне `main`

- `compat_profiles_v1.json` — облачные профили совместимости для **CN**, **Global** и **PCT** (оверрайды флагов `ThemeItem`, категорий применения и правил под свежие версии `com.bbk.theme` и `BBKLauncher2`); клиент читает файл с поддержкой `ETag`/`304`, а в оффлайне использует встроенный в APK профиль.
- `community_catalog.json` — синхронизированный каталог одобренных публикаций раздела «Сообщество» (темы `.itz`, безопасные `.apk`-иконпаки, шрифты, виджеты, превью-коллажи).
