"""Кирпичи и построение уровня."""

from collections.abc import Iterator
from dataclasses import dataclass

from game.settings import WIDTH


@dataclass
class Brick:
    """Один кирпич.

    Attributes:
        x: Левый край.
        y: Верхний край.
        color: Номер цвета в палитре.
        star: Есть ли звезда (двойные очки).
        width: Ширина.
        height: Высота.
    """

    x: float
    y: float
    color: int
    star: bool = False
    width: int = 62
    height: int = 26

    @property
    def points(self) -> int:
        """Очки за разрушение."""
        return 20 if self.star else 10


class Level:
    """Набор кирпичей, расположенных сеткой."""

    def __init__(self, rows: int, cols: int = 8) -> None:
        if rows < 1 or cols < 1:
            raise ValueError("Нужен хотя бы один ряд и один столбец")
        step_x, step_y = 68, 32
        left = (WIDTH - cols * step_x + 6) / 2
        self.bricks = [
            Brick(left + col * step_x, 100 + row * step_y,
                  color=(row * 3 + col * 5) % 4,
                  star=(row * 2 + col) % 5 == 0)
            for row in range(rows)
            for col in range(cols)
        ]

    def __iter__(self) -> Iterator[Brick]:
        return iter(self.bricks)

    def __len__(self) -> int:
        return len(self.bricks)

    def remove(self, brick: Brick) -> None:
        """Удалить разрушенный кирпич."""
        self.bricks.remove(brick)
