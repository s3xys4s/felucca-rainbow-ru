# m-bootloader

[Русский](#russian) · [English](#english)

<a id="russian"></a>

## Русский

`fm1-uboot-1.2.fwsc` — m-bootloader 1.2 от Julius Vitkauskas (MIT, `LICENSE`),
из [jvitkauskas/m-bootloader](https://github.com/jvitkauskas/m-bootloader),
в варианте, который fm1-base (Charles Vestal) поставляет для Album.
Установщик может записать его после прошивки: удерживайте PLAY при включении
для меню восстановления или REC для режима обновления, даже если прошивка
не запускается. `web/make_site.py` копирует файл в `firmware/` и добавляет его
SHA-256 в установщик. Вариант предлагается только при совпадении файла
и идентификатора `FM-1_099`.

Эта возможность скрыта, пока её не проверят на FM1 с данной прошивкой.
Для отображения добавьте `?mboot` к адресу установщика.

Это документация необязательного загрузчика из исходного проекта.
Сообщение об успешной работе RU-прошивки не подтверждает отдельную проверку
этого способа установки загрузчика. Основная инструкция RU-форка:
[установка](../../docs/ru/INSTALL.md).

<a id="english"></a>

## English

`fm1-uboot-1.2.fwsc` is m-bootloader 1.2 by Julius Vitkauskas (MIT, `LICENSE`), from
[github.com/jvitkauskas/m-bootloader](https://github.com/jvitkauskas/m-bootloader), as fm1-base (Charles Vestal) ships
it for Album. The installer can write it after the firmware: hold PLAY while switching on for a recovery menu, or REC
for update mode, even when a firmware won't start. `web/make_site.py` copies it to `firmware/` and puts its SHA-256 in
the installer, which offers it only when the file matches and its identity is FM-1_099.

The option stays hidden until it has been tried on an FM-1 running this firmware: add `?mboot` to the installer's
address to see it.

This describes an optional upstream bootloader. The successful RU firmware
hardware report does not establish that this separate bootloader installation
path was tested. The RU fork's main [installation guide](../../docs/ru/INSTALL.md)
is in Russian.
