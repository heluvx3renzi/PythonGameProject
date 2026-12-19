"""Платформа игрока."""

from game.settings import WIDTH


class Paddle:
    """Платформа, отбивающая мяч.

    Attributes:
        x: Левый край.
        y: Верхний край.
        width: Ширина.
        height: Высота.
        speed: Скорость, пикселей в секунду.
    """

    def __init__(self, width: int, y: int = 480, speed: float = 560) -> None:
        self.width = width
        self.height = 18
        self.speed = speed
        self.y = y
        self.x = (WIDTH - width) / 2

    def move(self, direction: int, dt: float) -> None:
        """Сдвинуть платформу, не выпуская за края окна.

        Args:
            direction: -1 (влево), 0 или 1 (вправо).
            dt: Время кадра в секундах.
        """
        new_x = self.x + direction * self.speed * dt
        self.x = max(0.0, min(new_x, WIDTH - self.width))

    @property
    def center(self) -> float:
        """Координата центра по горизонтали."""
        return self.x + self.width / 2
