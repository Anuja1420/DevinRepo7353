# Calculator App

A simple calculator app built with the Python stack (tkinter GUI, standard library only — no external dependencies).

Implements [#1](https://github.com/Anuja1420/DevinRepo7353/issues/1).

## Features

- Basic arithmetic: `+`, `-`, `*`, `/`, `%`, `**`
- Parentheses and operator precedence
- Unary plus/minus and a `±` negate button
- Decimal numbers
- Clear (`C`), backspace (`⌫`), and keyboard input support
- Safe expression evaluation via `ast` — no `eval()`

## Requirements

- Python 3.8+ with tkinter (`sudo apt install python3-tk` on Debian/Ubuntu)

## Run

```bash
python main.py
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Project structure

```
main.py              Entry point
calculator/
  __init__.py
  core.py            Safe expression evaluation logic
  gui.py             Tkinter GUI
tests/
  test_core.py       Unit tests for the evaluation logic
```
