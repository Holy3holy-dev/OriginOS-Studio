# OTA-обновления и JSON API каталога (`update.json` и `catalog.json`)

Публичный репозиторий `Holy3holy-dev/OriginOS-Studio` является источником онлайн-каталога и проверки обновлений для всех веток приложения.

## Активные каналы

Базовый адрес: `https://raw.githubusercontent.com/Holy3holy-dev/OriginOS-Studio/<branch>/`

| Ветка (`<branch>`) | Назначение | Манифест обновлений | Манифест каталога |
| --- | --- | --- | --- |
| `main` | CN Stable (и в будущем Unified 4.0) | `main/update.json` | `main/catalog.json` |
| `beta` | CN Beta | `beta/update.json` | `beta/catalog.json` |
| `global` | Global Stable | `global/update.json` | `global/catalog.json` |
| `global-beta` | Global Beta | `global-beta/update.json` | `global-beta/catalog.json` |

Для совместимости с ранними версиями также поддерживаются зеркальные файлы `origin_studio_update.json` и `origin_studio_catalog.json`.

## Структура для авторов контента и релизов

- Крупные бинарные APK-файлы новых сборок публикуются в **GitHub Releases**, а в `update.json` указываются `versionCode`, `versionName`, `apkUrl` и `changelog`.
- Элементы каталога в `catalog.json` используют поля `id`, `kind` (`theme`, `iconpack`, `font`, `wallpaper`, `kwgt`, `aod`), `title`, `subtitle`, `author`, `previewUrl`, `downloadUrl`, `sizeBytes` и параметры стиля.
- Все ссылки веток `main`, `beta`, `global`, `global-beta` сохраняются без удаления, чтобы установленные у пользователей старые сборки продолжали корректно проверять обновления и загружать каталог.
