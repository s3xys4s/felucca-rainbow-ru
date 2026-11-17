# Сборка русской версии

Команды выполняются из корня репозитория в Linux x86-64 или WSL Ubuntu.
Основная инструкция исходного проекта: [BUILDING.md](../../BUILDING.md).

## Среда подготовленного выпуска

| Компонент | Версия |
| --- | --- |
| Python | 3.12 |
| Pillow / fontTools | 13.0.0 / 4.68.0 |
| JieLi Linux pi32v2 toolchain | `jieli-linux-toolchains-20260730.1` |
| AC79 SDK | `AC79NN_SDK_V1.2.1_2023-12-13`, коммит `d179b4484759423312073f5fbb232501aa491047` |
| Emscripten | 3.1.74 |
| DaisySP для дополнительного сравнения | `2c72eaf9eac5fc0dca1919d65d606da907832618` |

Компилятор: [инструкция загрузки](../../tools/get_toolchain.sh).
SDK: [JieLi AC79](https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK).
Эмулятор: [emsdk](https://github.com/emscripten-core/emsdk).
Эталон звуковых моделей: [DaisySP](https://github.com/electro-smith/DaisySP).

## Прошивка

Создайте среду Python и задайте реальные пути к установленным компилятору и SDK:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ru.txt
export JIELI_TOOLCHAIN=/path/to/toolchain
export AC79_SDK=/path/to/AC79-SDK
python tools/build.py --board fm1 --lang ru
```

Результат: `build/felucca-ru.fwsc`. Не используйте `--release` для воспроизведения
включённого пакета: этот параметр меняет версию и идентификатор пакета.
SDK-файлы проверяются по SHA-256 в `tools/build.py`.

## Быстрая проверка русификации

После установки Python-зависимостей и обычного компилятора C:

```sh
sh tests/check_ru_repository.sh
```

Эта же команда используется в GitHub Actions. Она проверяет готовый пакет,
создаёт русские таблицы и шрифты и запускает `tests/ru_test.c` на компьютере.
SDK, специальный компилятор и подключённый прибор для неё не нужны.

## Эмулятор

Установите и активируйте Emscripten 3.1.74. После быстрой проверки таблицы
уже созданы; для сборки эмулятора выполните:

```sh
. /path/to/emsdk/emsdk_env.sh
KID_LANG=ru EMU_CFLAGS=-DKID_LANG=1 sh web/emu/build.sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory build/emu
```

Откройте `http://127.0.0.1:8000`. Для звука нажмите на страницу.
Эмулятор запускается на компьютере и не устанавливает прошивку на прибор.

## Полный набор проверок

После сборки прошивки и настройки Emscripten, Node.js и компилятора C:

```sh
cp build/felucca-ru.fwsc build/felucca.fwsc
KID_LANG=ru EMU_CFLAGS=-DKID_LANG=1 sh tests/run_tests.sh
```

Для сравнения звука и инструкций сначала отдельно соберите оригинал из
`upstream-before-ru`. Перед полным тестом задайте абсолютные пути:

```sh
export FELUCCA_ORIGINAL_WASM=/path/to/original/build/emu/felucca.wasm
export FELUCCA_ORIGINAL_DIS=/path/to/original/build/felucca.dis
export DAISYSP=/path/to/DaisySP
```

Для проверки отката скачайте официальный V15 по [инструкции](INSTALL.md)
и положите его в корень репозитория как `FM-1_v15.fwsc`.
Тест работает с программной моделью прибора. Эти дополнительные проверки
могут пропускаться, если не подготовить эталоны и файлы.
