"""Мяч и его отскоки."""

import math

from game.settings import WIDTH

TOP_WALL = 64


class Ball:
    """Мяч с позицией и вектором скорости."""

    radius = 9

    def __init__(self, speed: float) -> None:
        self.speed = speed
        self.x = 0.0
        self.y = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.launched = False

    def attach(self, x: float, y: float) -> None:
        """Положить мяч на платформу до запуска."""
        self.x, self.y = x, y - self.radius
        self.vx = self.vy = 0.0
        self.launched = False

    def launch(self, angle: float = 25) -> None:
        """Запустить мяч под углом к вертикали (в градусах)."""
        radians = math.radians(angle)
        self.vx = self.speed * math.sin(radians)
        self.vy = -self.speed * math.cos(radians)
        self.launched = True

    def move(self, dt: float) -> None:
        """Переместить мяч и отразить его от стен и потолка."""
        self.x += self.vx * dt
        self.y += self.vy * dt
        if self.x - self.radius < 0:
            self.x, self.vx = self.radius, abs(self.vx)
        elif self.x + self.radius > WIDTH:
            self.x, self.vx = WIDTH - self.radius, -abs(self.vx)
        if self.y - self.radius < TOP_WALL:
            self.y, self.vy = TOP_WALL + self.radius, abs(self.vy)

    def overlaps(self, x: float, y: float, width: float,
                 height: float) -> bool:
        """Проверить пересечение круга с прямоугольником."""
        near_x = max(x, min(self.x, x + width))
        near_y = max(y, min(self.y, y + height))
        return math.hypot(self.x - near_x, self.y - near_y) <= self.radius
