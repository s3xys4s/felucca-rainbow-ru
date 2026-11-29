# Сопровождение форка и выпусков

Публичный репозиторий: [s3xys4s/felucca-rainbow-ru](https://github.com/s3xys4s/felucca-rainbow-ru).
Он создан как настоящий GitHub-форк
[Felucca Rainbow](https://github.com/joshbartlettband-web/felucca-rainbow).
Основная публичная ветка — `main`.

## Получение исходников

```sh
git clone https://github.com/s3xys4s/felucca-rainbow-ru.git
cd felucca-rainbow-ru
git remote add upstream https://github.com/joshbartlettband-web/felucca-rainbow.git
```

Связь с оригиналом, закреплённая база и порядок проверки новых изменений
описаны в [FORK.md](FORK.md).

## Перед следующим выпуском

1. Соберите прошивку по [BUILDING.md](BUILDING.md) и выполните нужные проверки.
2. Обновите `.fwsc`, SHA-256, происхождение сборки и описание результатов.
3. Убедитесь, что публичная ветка и публикуемые теги не содержат локальных материалов.
   Отправляйте конкретную ветку и конкретный тег; не используйте `git push --all` или `--mirror`.
4. Создайте выпуск GitHub с исходниками, прошивкой и контрольной суммой.
   Сохраните пометку **pre-release**, пока не проведены аппаратные испытания.

Первый предварительный выпуск: `v1.1.5-ru.1-preview`.
Внутренняя версия прошивки — 1.1.5, пакет — `FM-1_900`.
Описание: [release/NOTES.md](../../release/NOTES.md).

GitHub Actions проверяет локализацию и готовый пакет, но не выполняет
аппаратные испытания и не публикует обновления автоматически.
