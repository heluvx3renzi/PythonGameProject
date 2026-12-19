"""Игровая логика без отрисовки, поэтому её легко тестировать."""

from enum import Enum, auto

from game.ball import Ball
from game.level import Brick, Level
from game.paddle import Paddle
from game.settings import DIFFICULTIES, HEIGHT, GameConfig


class State(Enum):
    """Состояние партии."""

    PLAYING = auto()
    WON = auto()
    LOST = auto()


class Session:
    """Одна партия: платформа, мяч, кирпичи, очки и жизни."""

    def __init__(self, config: GameConfig) -> None:
        level = DIFFICULTIES[config.difficulty]
        self.paddle = Paddle(level.paddle_width)
        self.ball = Ball(level.ball_speed * config.speed)
        self.level = Level(level.rows)
        self.lives = level.lives if config.lives is None else config.lives
        self.score = 0
        self.bricks_broken = 0
        self.duration = 0.0
        self.state = State.PLAYING
        self._reset_ball()

    def _reset_ball(self) -> None:
        self.ball.attach(self.paddle.center, self.paddle.y)

    def launch(self) -> None:
        """Запустить мяч, если он лежит на платформе."""
        if not self.ball.launched and self.state is State.PLAYING:
            self.ball.launch()

    def update(self, direction: int, dt: float) -> None:
        """Обновить партию на один кадр.

        Args:
            direction: Направление платформы: -1, 0 или 1.
            dt: Время кадра в секундах.
        """
        if self.state is not State.PLAYING:
            return
        self.duration += dt
        self.paddle.move(direction, dt)
        if not self.ball.launched:
            self._reset_ball()
            return
        # Мелкие шаги не дают быстрому мячу пролететь сквозь объекты.
        steps = 4
        for _ in range(steps):
            self.ball.move(dt / steps)
            self._hit_paddle()
            self._hit_brick()
            if self.ball.y - self.ball.radius > HEIGHT:
                self._lose_life()
            if self.state is not State.PLAYING or not self.ball.launched:
                break

    def _hit_paddle(self) -> None:
        paddle, ball = self.paddle, self.ball
        if ball.vy > 0 and ball.overlaps(paddle.x, paddle.y,
                                         paddle.width, paddle.height):
            # Чем дальше от центра платформы, тем острее угол отскока.
            offset = (ball.x - paddle.center) / (paddle.width / 2)
            ball.launch(max(-1.0, min(offset, 1.0)) * 60)

    def _hit_brick(self) -> None:
        hit: Brick | None = next(
            (b for b in self.level
             if self.ball.overlaps(b.x, b.y, b.width, b.height)), None)
        if hit is None:
            return
        if hit.x <= self.ball.x <= hit.x + hit.width:
            self.ball.vy = -self.ball.vy
        else:
            self.ball.vx = -self.ball.vx
        self.level.remove(hit)
        self.score += hit.points
        self.bricks_broken += 1
        if not self.level:
            self.state = State.WON

    def _lose_life(self) -> None:
        self.lives -= 1
        if self.lives <= 0:
            self.state = State.LOST
        self._reset_ball()
