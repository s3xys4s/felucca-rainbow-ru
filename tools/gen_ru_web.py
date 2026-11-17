#!/usr/bin/env python3
"""Translate the emulator wrapper, preserving the FM1's printed button labels."""
import sys
from pathlib import Path
p=Path(sys.argv[1]); s=p.read_text(encoding='utf8')
for a,b in {
 '<html lang="en">':'<html lang="ru">', '<title>Felucca</title>':'<title>Felucca Rainbow — русская версия</title>',
 'aria-label="The screen"':'aria-label="Экран синтезатора"','Switch on':'Включить','Starting…':'Запускаю…',
 'go.textContent = "On"':'go.textContent = "Включён"',
 "<kbd>O</kbd> keys":"<kbd>O</kbd> — ноты",'Shift</kbd>-click holds a button':'Shift</kbd> + щелчок — удерживать кнопку',
 'Felucca by Leo Kuroshita':'Felucca: Leo Kuroshita','browser build after charlesvestal\'s':'эмулятор на основе проекта charlesvestal',
 'DotGothic16 font':'шрифт DotGothic16',
 '<nav><a href="../installer/">Install</a><a href="../editor/">Editor</a><a href="https://github.com/hugelton/Felucca">Source</a></nav>':'<nav><a href="https://github.com/joshbartlettband-web/felucca-rainbow">Исходный проект Rainbow</a></nav>',
 'M-VAVE and FM-1 are trademarks of their respective owners. Felucca is not affiliated with or endorsed by them.':'M-VAVE и FM-1 — товарные знаки их владельцев. Felucca — независимый проект.',
 'Could not start: ':'Не удалось запустить: ','. A current Chrome, Edge, Firefox or Safari should work.':'. Откройте в современном Chrome, Edge, Firefox или Safari.',
 '(preview)':'(проверочная сборка)',
}.items(): s=s.replace(a,b)
s=s.replace('const KEYNAMES = ["F", "F♯", "G", "G♯", "A", "A♯", "B", "C", "C♯", "D", "D♯", "E"];',
 'const KEYNAMES = ["ФА", "ФА#", "СОЛЬ", "СОЛЬ#", "ЛЯ", "ЛЯ#", "СИ", "ДО", "ДО#", "РЕ", "РЕ#", "МИ"];')
s=s.replace('<p class="keys">','<p class="keys">PRESETS — друг · ALGORITHM — режим · PLAY — играть · SEQ — мелодия<br>Ручки: тяните мышью вверх или вниз. Названия кнопок повторяют надписи на FM1.<br>')
p.write_text(s,encoding='utf8')
