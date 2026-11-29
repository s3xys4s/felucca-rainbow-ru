# Felucca Rainbow RU

[Русский](#russian) · [English](#english)

<a id="russian"></a>

[![Russian localization](https://github.com/s3xys4s/felucca-rainbow-ru/actions/workflows/ru.yml/badge.svg)](https://github.com/s3xys4s/felucca-rainbow-ru/actions/workflows/ru.yml)
[![License: GPL-3.0-only](https://img.shields.io/badge/license-GPL--3.0--only-blue)](LICENSE)

**Русский форк [Felucca Rainbow](https://github.com/joshbartlettband-web/felucca-rainbow)
для M-VAVE FM1**, основанный на версии 1.1.5. Rainbow, в свою очередь, — форк
[Felucca](https://github.com/hugelton/Felucca) от Hügelton Instruments.

**AI-generated / AI-assisted.** Русификация, её доработки, дополнительные тесты
и документация этого форка созданы с помощью **OpenAI Codex** по заданиям
и обратной связи человека. Авторство исходной Felucca и Rainbow принадлежит
их разработчикам. [Подробно об использовании ИИ](AI_USAGE.md).

**Статус: проверено на настоящем FM1.** 29 ноября 2026 года получено
подтверждение от пользователя: прошивка работает без проблем на старой ревизии
FM1 без логотипа под дисплеем. Программные проверки также пройдены.

![Восемь режимов Rainbow на русском](docs/ru/screenshots/all-modes.png)

## Зачем мы сделали форк

**Форк был сделан для русскоязычного ребёнка:** чтобы читать игровые подсказки,
выбирать персонажей и учить ноты на русском, без необходимости сначала
разбираться в английских надписях. Так на инструменте появились привычные **ДО–РЕ–МИ**.

Перевода строк оказалось недостаточно. Понадобились кириллические шрифты,
подгонка длинных слов под маленький экран и исправление отображения **СОЛЬ#**
в режиме «По нотам». Отдельный форк позволяет хранить эти изменения,
проверенную сборку и русские инструкции вместе, сохраняя историю оригинала.

Цель — русскоязычный интерфейс при сохранении звука, песен, управления
и форматов данных базовой версии. Это независимая локализация;
её поддержка не возлагается на авторов исходных проектов.

## Что изменилось

- Переведены восемь детских режимов, приветствие, игровые сообщения и подсказки.
- Русифицированы экранные меню, параметры и сообщения взрослого режима Felucca.
- Переведены названия песен, шляп и персонажей, включая Эйприл, Губерта, Слайми и Гу.
- Добавлены кириллица, русская оболочка эмулятора и все 12 названий нот:
  ДО, ДО#, РЕ, РЕ#, МИ, ФА, ФА#, СОЛЬ, СОЛЬ#, ЛЯ, ЛЯ#, СИ.
- Исправлены размеры текста и обводки длинных нот; добавлены проверки перевода
  и сравнение звука с оригиналом.

![Имена персонажей](docs/ru/screenshots/russian-names.png)

Звуковые движки, мелодии, MIDI и форматы сохранения не менялись.
Первая белая клавиша — **ФА3 (F3, MIDI 53)**, первая ДО — пятая белая.
Используется международная нумерация октав; диапазон клавиш — F3–G5.

Технические обозначения MIDI, USB и FM6, а также надписи на физических кнопках
сохраняют привычное написание. Взрослый редактор имён проектов остаётся
с исходным латинским набором символов. Длинные пользовательские строки
могут сокращаться многоточием, как в оригинале.

## Скачать и установить

- [Выпуски](https://github.com/s3xys4s/felucca-rainbow-ru/releases).
- [Готовая прошивка](release/felucca-rainbow-ru.fwsc) — 610 086 байт, пакет `FM-1_900`.
- [Установка через M-UPGRADE и возврат к заводской V15](docs/ru/INSTALL.md).
- [SHA-256](release/SHA256SUMS.txt) и [описание выпуска](release/NOTES.md).

Пакет предназначен **только для M-VAVE FM1**. Перед установкой сохраните
нужные данные прибора и подготовьте файл V15 по инструкции.
На странице `.fwsc` в GitHub скачайте исходный файл через **Download raw file**.

```text
SHA-256: 0bd39cc9b80cd6af482b2be91a1ebeb12e7b55ba395eff33e1256c7a3a6db402
```

Драйвер базового проекта предусматривает старую и новую ревизии Flash.
Успешная работа подтверждена пользователем на старой ревизии FM1;
это не означает проверки всех аппаратных вариантов.
Отсутствие логотипа под экраном не заменяет определение микросхемы.

Для взрослого режима держите **HOME + SAVE вместе 3 секунды**.
После следующего включения снова запустится Rainbow.

## Что проверено

| Проверка подготовленной прошивки | Результат |
| --- | --- |
| Полный набор тестов на компьютере | `ALL HOST TESTS PASSED` |
| 96 друзей × 3 высоты, 12 038 418 стереокадров | Побайтовое совпадение с оригиналом |
| 34 последовательности песен | Без изменений |
| 146 экранов × 10 палитр; отдельно 156 экранов варианта FM4 | Без ошибок проверки компоновки |
| 51 звуковая процедура для процессора FM1 | Число инструкций и вызовов совпадает с оригиналом |
| Установка и откат V15 | Проверены на программной модели |
| Настоящий FM1, старая ревизия | Пользователь подтвердил работу без проблем 29.11.2026 |

[Результаты и ограничения](docs/ru/TESTING.md) ·
[журналы](docs/ru/reports/README.md) ·
[сборка прошивки и эмулятора](docs/ru/BUILDING.md).
GitHub Actions запускает короткий набор проверок русификации и готового пакета.

## Связь с оригиналом

Исходная цепочка: **Hügelton/Felucca → Josh Bartlett/Felucca Rainbow → этот RU-форк**.
База локализации — коммит
[`752452d`](https://github.com/joshbartlettband-web/felucca-rainbow/commit/752452d0950ca984dda607c0c742da793a5f75e3),
сохранённый тегом `upstream-before-ru`. Код русской прошивки —
[`e62ad16`](https://github.com/s3xys4s/felucca-rainbow-ru/commit/e62ad1692124f480a5417ed78c03cf9e282621d4).
Новые коммиты оформления не меняют включённый бинарный файл.

[Причины форка и работа с upstream](docs/ru/FORK.md) ·
[изменения относительно базы](https://github.com/s3xys4s/felucca-rainbow-ru/compare/752452d0950ca984dda607c0c742da793a5f75e3...main) ·
[правила участия](CONTRIBUTING.md).
Ошибки русской версии сообщайте в [Issues этого форка](https://github.com/s3xys4s/felucca-rainbow-ru/issues).

## Авторы и лицензии

- **Leo Kuroshita / Hügelton Instruments** — исходная Felucca.
- **Josh Bartlett и участники Felucca Rainbow** — Rainbow и его исходные возможности.

Код Felucca и локализация — **GPL-3.0-only**.
Авторство, история и лицензии исходных компонентов сохранены:
[LICENSE](LICENSE), [LICENSING.md](LICENSING.md), [LICENSES](LICENSES),
[ATTRIBUTION.txt](ATTRIBUTION.txt), [CREDITS.md](CREDITS.md).

Оригинальная документация: [README.upstream.md](README.upstream.md),
[RAINBOW.md](RAINBOW.md), [BUILDING.md](BUILDING.md).
Её ссылки на установки и загрузки относятся к исходным проектам.
Форк не связан с M-VAVE и не является официальной прошивкой производителя.

---

<a id="english"></a>

## English

[Русский](#russian) · **English**

**A Russian-language fork of [Felucca Rainbow](https://github.com/joshbartlettband-web/felucca-rainbow)
for the M-VAVE FM1**, based on version 1.1.5. Rainbow is itself a fork of
[Felucca](https://github.com/hugelton/Felucca) by Hügelton Instruments.

**AI-generated / AI-assisted.** This fork's localization, UI changes, additional
tests and documentation were produced with **OpenAI Codex**, following human
instructions and feedback. The original Felucca and Rainbow remain the work
of their respective developers. [AI disclosure](AI_USAGE.md).

**Status: tested on a physical FM1.** On November 29, 2026, a user confirmed
that this firmware works without problems on an older FM1 revision, with no logo
below the display. Automated software checks also passed.

![Eight Rainbow modes in Russian](docs/ru/screenshots/all-modes.png)

### Why we made this fork

**This fork was made for a Russian-speaking child:** to read the game instructions,
choose characters and learn note names in Russian without having to understand
English text first. It brings familiar **ДО–РЕ–МИ** names to the instrument.

Replacing strings was not enough. Cyrillic fonts, layout changes for longer words
and a fix for the **СОЛЬ# (G-sharp)** label in Follow mode were needed.
A separate fork keeps those changes, a reproducible firmware package and Russian
instructions together while preserving the original project's history.

The aim is a Russian interface with the base version's sound, songs, controls
and storage formats intact. This is an independent localization; its support
is not the responsibility of the upstream developers.

### What changed

- Translated all eight children's modes, greetings, game messages and help text.
- Localized the on-screen menus, parameters and messages of the full Felucca mode.
- Localized song, hat and character names, including April, Goobert, Slimy and Goo.
- Added Cyrillic fonts, a Russian emulator shell and all twelve note labels:
  ДО, ДО#, РЕ, РЕ#, МИ, ФА, ФА#, СОЛЬ, СОЛЬ#, ЛЯ, ЛЯ#, СИ.
- Fixed text sizing and outline thickness for long note labels; added localization
  checks and audio comparisons against the original.

![Localized character names](docs/ru/screenshots/russian-names.png)

The sound engines, melodies, MIDI and storage formats are unchanged.
The first white key is **F3 (MIDI 53)**; the first C is the fifth white key.
The physical key range is F3–G5, using scientific pitch notation.

Technical labels such as MIDI, USB and FM6, and the physical button names,
retain their familiar spelling. The full-mode project-name editor keeps its
original Latin character set. Long user-entered strings may still be shortened
with an ellipsis, as in the original.

### Download and install

- [Releases](https://github.com/s3xys4s/felucca-rainbow-ru/releases).
- [Firmware package](release/felucca-rainbow-ru.fwsc): 610,086 bytes, identity `FM-1_900`.
- [M-UPGRADE installation and return to official V15](docs/ru/INSTALL.md) (Russian).
- [SHA-256](release/SHA256SUMS.txt) and [release notes](release/NOTES.md) (Russian / English).

This package is **only for the M-VAVE FM1**. Back up the data you need and prepare
the official V15 recovery file described in the installation guide.
On the GitHub `.fwsc` page, use **Download raw file**.

```text
SHA-256: 0bd39cc9b80cd6af482b2be91a1ebeb12e7b55ba395eff33e1256c7a3a6db402
```

The base project's driver supports the old and new Flash variants. The hardware
report here covers an older FM1 revision; it does not establish compatibility
with every revision. The absence of a logo does not identify the Flash chip.

To enter the full Felucca mode, hold **HOME + SAVE together for 3 seconds**.
The next power-on starts Rainbow again.

### Verification

| Check | Result |
| --- | --- |
| Full host-side test suite | `ALL HOST TESTS PASSED` |
| 96 characters × 3 pitches, 12,038,418 stereo frames | Byte-identical to the original |
| 34 song sequences | Unchanged |
| 146 screens × 10 palettes; separately, 156 screens for the FM4 variant | No layout-check errors |
| 51 audio routines for the FM1 processor | Instruction and call counts match the original |
| Installation and V15 rollback | Passed in the software device model |
| Physical FM1, older revision | User reported no problems on November 29, 2026 |

The hardware report describes successful use; it does not include a separate
test report for factory-firmware rollback.
[Results and limits](docs/ru/TESTING.md) (Russian) ·
[test logs](docs/ru/reports/README.md) (Russian / English) ·
[firmware and emulator builds](docs/ru/BUILDING.md) (Russian).
GitHub Actions runs a smaller localization and packaged-release check.

### Upstream relationship

**Hügelton/Felucca → Josh Bartlett/Felucca Rainbow → this RU fork.**
The localization baseline is
[`752452d`](https://github.com/joshbartlettband-web/felucca-rainbow/commit/752452d0950ca984dda607c0c742da793a5f75e3),
preserved as `upstream-before-ru`. The firmware source is
[`e62ad16`](https://github.com/s3xys4s/felucca-rainbow-ru/commit/e62ad1692124f480a5417ed78c03cf9e282621d4).
Later documentation changes do not alter the included firmware binary.

[Fork rationale and upstream workflow](docs/ru/FORK.md) (Russian) ·
[changes from the baseline](https://github.com/s3xys4s/felucca-rainbow-ru/compare/752452d0950ca984dda607c0c742da793a5f75e3...main) ·
[contributing](CONTRIBUTING.md) (Russian).
Please report Russian-version issues in [this fork's issue tracker](https://github.com/s3xys4s/felucca-rainbow-ru/issues).

### Credits and licenses

- **Leo Kuroshita / Hügelton Instruments** — the original Felucca.
- **Josh Bartlett and Felucca Rainbow contributors** — Rainbow and its original features.

Felucca code and the localization are licensed under **GPL-3.0-only**.
Original attribution, history and component licenses are preserved:
[LICENSE](LICENSE), [LICENSING.md](LICENSING.md), [LICENSES](LICENSES),
[ATTRIBUTION.txt](ATTRIBUTION.txt), [CREDITS.md](CREDITS.md).

Upstream documentation: [README.upstream.md](README.upstream.md),
[RAINBOW.md](RAINBOW.md), [BUILDING.md](BUILDING.md).
Its installation and download links point to the upstream projects.
This fork is independent of M-VAVE and is not official manufacturer firmware.
