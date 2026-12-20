# Dopamine New Year (Breakout)

Новогодний Breakout на Python и pygame.
Авторы: **Titova Kamila** и **Gladkova Nadezhda**.

## Установка (Windows)

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

Для Linux и macOS активация: `source .venv/bin/activate`.
Используется `pygame-ce` (в коде это обычный `import pygame`).
Если установлен старый `pygame`, сначала удалите его: `pip uninstall pygame`.

## Запуск

    python main.py --player Alex --difficulty hard --speed 1.2 --lives 3

Сложность: `easy`, `normal`, `hard`. Скорость: от 0.5 до 2.0.

## Управление

Стрелки или A/D — движение, пробел или клик — запуск мяча,
P или кнопка паузы — пауза, Esc — выход.
Кирпич со звездой даёт 20 очков, обычный — 10.

## Результаты, тесты, документация

Результаты сохраняются в `results/results.json`.

    python -m unittest -v
    python -m sphinx -b html docs docs/_build/html

## Структура

- `main.py` — запуск и аргументы командной строки
- `game/` — настройки, объекты, логика, сохранение, оформление, окно
- `tests/` — тесты unittest
- `docs/` — документация Sphinx
