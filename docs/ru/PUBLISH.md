# Публикация на GitHub

Репозиторий подготовлен локально. Ветка — `main`; история исходного проекта
и коммит русификации сохранены. Удалённый адрес не задан.

## Через GitHub Desktop

1. Войдите в свой аккаунт GitHub Desktop.
2. Выберите **File → Add local repository** и укажите папку этого репозитория.
3. Нажмите **Publish repository**. Рекомендуемое имя: `felucca-rainbow-ru`.
4. В описании можно написать: `Русская версия Felucca Rainbow для M-VAVE FM1`.
5. Для открытого репозитория снимите **Keep this code private**, затем нажмите
   **Publish Repository**.

Порядок соответствует [инструкции GitHub](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop?platform=windows).

## Через Git

Создайте на GitHub пустой репозиторий без README, лицензии и `.gitignore`.
Скопируйте его HTTPS-адрес и выполните из локальной папки:

```sh
git remote add origin HTTPS_URL_ВАШЕГО_РЕПОЗИТОРИЯ
git push -u origin main
git push origin upstream-before-ru
```

Замените `HTTPS_URL_ВАШЕГО_РЕПОЗИТОРИЯ` адресом, показанным GitHub.
Если публиковали через Desktop, адрес уже задан: достаточно отправить тег
командой `git push origin upstream-before-ru`.

## Предварительный выпуск

После публикации откройте **Releases → Draft a new release**.
Создайте тег `v1.1.5-ru.1-preview` на `main` и отметьте **Set as a pre-release**.
Вставьте текст из [release/NOTES.md](../../release/NOTES.md).
Приложите `release/felucca-rainbow-ru.fwsc` и `release/SHA256SUMS.txt`.
Исходники и тексты лицензий остаются доступными в репозитории и архиве тега.

Это название предварительного выпуска; внутренняя версия исходной прошивки
остаётся 1.1.5, идентификатор пакета — `FM-1_900`.
Обозначение предварительного выпуска следует сохранять до аппаратных испытаний.

После отправки откройте вкладку Actions и дождитесь проверки **Russian localization**.
Она проверяет готовый пакет и короткий набор тестов; не прошивает устройства
и не публикует сайт. Автоматической загрузки в чужой репозиторий нет.
