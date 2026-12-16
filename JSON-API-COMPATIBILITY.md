# OTA-обновления и JSON API каталога (`update.json` и `catalog.json`)

[← Назад к README](README.md) · [Дорожная карта](ROADMAP.md)

Публичный репозиторий `Holy3holy-dev/OriginOS-Studio` является источником онлайн-каталога и проверки обновлений для всех веток приложения.

## Активные каналы

Базовый адрес raw-файлов: `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/<branch>/`  
(Также поддерживается резервная выдача через `cdn.jsdelivr.net` без изменения формата JSON.)

| Ветка (`<branch>`) | Назначение | Манифест обновлений | Манифест каталога |
| --- | --- | --- | --- |
| `main` | CN Stable (и в будущем Unified 4.0) | `main/update.json` | `main/catalog.json` |
| `beta` | CN Beta | `beta/update.json` | `beta/catalog.json` |
| `global` | Global Stable | `global/update.json` | `global/catalog.json` |
| `global-beta` | Global Beta | `global-beta/update.json` | `global-beta/catalog.json` |

Для обратной совместимости со старыми сборками (включая `2.x` и `1.x`) в ветках сохраняются зеркальные файлы `origin_studio_update.json` и `origin_studio_catalog.json`.

## Правила публикации и обратной совместимости

- Крупные бинарные APK-файлы новых сборок размещаются исключительно в **GitHub Releases**, а в `update.json` передаются `versionCode`, `versionName`, `apkUrl`, `apkSizeBytes`, `catalogUrl` и `changelog`.
- Элементы каталога в `catalog.json` используют поля `id`, `kind` (`theme`, `iconpack`, `font`, `wallpaper`, `kwgt`, `aod`), `title`, `subtitle`, `author`, `previewUrl`, `downloadUrl`, `sizeBytes` и метаданные стиля.
- Существующие URL веток `main`, `beta`, `global`, `global-beta` и структура JSON не удаляются и не ломаются при выпуске будущих версий **4.0 Unified**, чтобы пользователи старых сборок без сбоев получали OTA-уведомления и каталог.

## Дополнительные JSON-файлы в корне `main`

- `compat_profiles_v1.json` — облачные профили совместимости для **CN**, **Global** и **PCT** (оверрайды флагов `ThemeItem`, категорий применения и параметров совместимости для новых версий `com.bbk.theme` и `com.bbk.launcher2`); клиент читает файл с поддержкой `ETag`/`304`, а в оффлайне использует встроенный в APK профиль.
- `community_catalog.json` — синхронизированный каталог одобренных публикаций сообщества.
