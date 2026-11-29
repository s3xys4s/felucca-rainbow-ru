# Felucca Rainbow RU — предварительный выпуск / preview release

[Русский](#russian) · [English](#english)

<a id="russian"></a>

Русский форк [Felucca Rainbow](https://github.com/joshbartlettband-web/felucca-rainbow) 1.1.5 для M-VAVE FM1.

**AI-generated / AI-assisted:** русификация, её доработки, дополнительные тесты
и документация подготовлены с OpenAI Codex по заданиям и обратной связи человека.
Исходная Felucca и Rainbow сохраняют авторство своих разработчиков.
Переведены детские режимы, экранный интерфейс Felucca, ноты, подсказки,
песни, шляпы и имена персонажей, включая Эйприл, Губерта, Слайми и Гу.
Исправлена надпись СОЛЬ# в режиме «По нотам».

**Проверено на настоящем FM1:** 29.11.2026 пользователь подтвердил работу
без проблем на старой ревизии, без логотипа под дисплеем. Полный набор
тестов на компьютере пройден. Звук 96 друзей в трёх высотах и все 34 последовательности песен
совпадают с оригиналом; обновление и откат проверены на программной модели.

Файл: `felucca-rainbow-ru.fwsc`, 610 086 байт, пакет `FM-1_900`.
SHA-256:

```text
0bd39cc9b80cd6af482b2be91a1ebeb12e7b55ba395eff33e1256c7a3a6db402
```

Перед установкой прочитайте [инструкцию по установке](https://github.com/s3xys4s/felucca-rainbow-ru/blob/main/docs/ru/INSTALL.md) и подготовьте
официальный файл V15 для возврата. Пакет предназначен только для FM1.

Полные соответствующие исходники находятся в этом репозитории:
русская прошивка собрана из коммита `e62ad1692124f480a5417ed78c03cf9e282621d4`.
Последующие изменения оформления не меняют включённый бинарный файл.
Лицензия кода — GPL-3.0-only; лицензии остальных компонентов сохранены
в `LICENSES/`, `LICENSING.md` и `ATTRIBUTION.txt`.

---

<a id="english"></a>

## English

A Russian-language fork of [Felucca Rainbow](https://github.com/joshbartlettband-web/felucca-rainbow)
1.1.5 for the M-VAVE FM1, made for a Russian-speaking child.

**AI-generated / AI-assisted:** localization, UI adaptations, additional tests
and documentation were produced with OpenAI Codex from human instructions
and feedback. Upstream Felucca and Rainbow retain their original authorship.

The children's modes, full Felucca interface, note labels, help text, songs,
hats and character names are localized. The G-sharp label (СОЛЬ#) in Follow mode is fixed.

**Tested on a physical FM1:** on November 29, 2026, a user confirmed that the firmware
works without problems on the older revision, with no logo below the display.
The full host test suite passed. Audio for 96 characters at three pitches and all
34 song sequences match the original. Installation and V15 rollback passed in
the software device model; physical rollback was not reported.

Package: `felucca-rainbow-ru.fwsc`, 610,086 bytes, identity `FM-1_900`.

```text
SHA-256: 0bd39cc9b80cd6af482b2be91a1ebeb12e7b55ba395eff33e1256c7a3a6db402
```

Read the [installation guide](https://github.com/s3xys4s/felucca-rainbow-ru/blob/main/docs/ru/INSTALL.md)
(Russian) and prepare the official V15 recovery file before installing.
This package is only for the FM1.

The firmware source commit is `e62ad1692124f480a5417ed78c03cf9e282621d4`.
The source is available in this repository; later documentation changes do not
alter the binary. Felucca and the localization are GPL-3.0-only. Other component
licenses are preserved in `LICENSES/`, `LICENSING.md` and `ATTRIBUTION.txt`.
