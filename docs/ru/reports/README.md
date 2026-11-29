# Журналы проверок / Verification logs

[Русский](#russian) · [English](#english)

<a id="russian"></a>

## Русский

Локальные сборки и тесты от 17 ноября 2026 года. Имена локального пользователя
и абсолютный путь рабочей папки заменены на `<user>` и `<workspace>`.
Результаты проверок не изменены.

- [Сборка русской прошивки](ru-build.log) и [полные тесты](ru-tests.log).
- [Сборка оригинала](baseline-build.log) и [тесты оригинала](baseline-tests.log).
- [Интерфейс](ui_new-report.txt), [выравнивание](ui_new-align.txt).
- [Вариант FM4](ui_fm4-report.txt), [выравнивание FM4](ui_fm4-align.txt).
- [Сравнение пакетов, файлов и звука](package-and-preservation.json).

В отчёте сравнения также есть запись о заводском V15, использованном в тестах.
Сам заводской файл в репозитории не распространяется.
Эти журналы отражают программные проверки на 17.11.2026. Поэтому поля
`hardware_tested` и `device_flashing_performed` в историческом отчёте равны `false`.
Позже, 29.11.2026, пользователь подтвердил работу без проблем на настоящем FM1
старой ревизии. Актуальный результат — в [TESTING.md](../TESTING.md)
и [provenance.json](../../../release/provenance.json).

<a id="english"></a>

## English

Local builds and tests from November 17, 2026. The local username and absolute
workspace path were replaced with `<user>` and `<workspace>`. Test results
have not been changed.

- [Russian firmware build](ru-build.log) and [full tests](ru-tests.log).
- [Original firmware build](baseline-build.log) and [original tests](baseline-tests.log).
- [UI report](ui_new-report.txt), [alignment](ui_new-align.txt).
- [FM4 variant](ui_fm4-report.txt), [FM4 alignment](ui_fm4-align.txt).
- [Package, file and audio comparison](package-and-preservation.json).

The comparison also records the official V15 package used in the tests.
That vendor firmware is not redistributed here.
These logs describe software checks as of November 17, 2026, so the historical
report retains `hardware_tested: false` and `device_flashing_performed: false`.
On November 29, 2026, a user subsequently confirmed that the firmware works
without problems on a physical FM1 of the older revision. The current status is
in [TESTING.md](../TESTING.md) (Russian) and [provenance.json](../../../release/provenance.json).
