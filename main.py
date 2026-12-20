"""Точка входа в игру Dopamine New Year (Breakout)."""

import argparse

from game.app import App
from game.settings import DIFFICULTIES, GameConfig


def positive_float(text: str) -> float:
    """Проверить, что аргумент является числом от 0.5 до 2.0.

    Args:
        text: Значение из командной строки.

    Returns:
        Множитель скорости.

    Raises:
        argparse.ArgumentTypeError: Если значение не подходит.
    """
    try:
        value = float(text)
    except ValueError as error:
        raise argparse.ArgumentTypeError("нужно число") from error
    if not 0.5 <= value <= 2.0:
        raise argparse.ArgumentTypeError("скорость должна быть от 0.5 до 2.0")
    return value


def parse_args(argv: list[str] | None = None) -> GameConfig:
    """Разобрать параметры командной строки.

    Args:
        argv: Список аргументов. ``None`` означает ``sys.argv``.

    Returns:
        Настройки игровой сессии.
    """
    parser = argparse.ArgumentParser(description="Breakout: Dopamine New Year")
    parser.add_argument("--player", default="Player", help="имя игрока")
    parser.add_argument("--difficulty", choices=list(DIFFICULTIES),
                        default="normal", help="сложность")
    parser.add_argument("--speed", type=positive_float, default=1.0,
                        help="множитель скорости мяча (0.5-2.0)")
    parser.add_argument("--lives", type=int, choices=range(1, 6),
                        help="количество жизней (1-5)")
    args = parser.parse_args(argv)
    return GameConfig(args.player, args.difficulty, args.speed, args.lives)


def main() -> None:
    """Запустить игру."""
    App(parse_args()).run()


if __name__ == "__main__":
    main()
