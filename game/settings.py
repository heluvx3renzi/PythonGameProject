"""Константы игры и настройки сессии."""

from dataclasses import dataclass

WIDTH, HEIGHT = 960, 540
FPS = 60
FOUNDERS = ("Titova Kamila", "Gladkova Nadezhda")
RESULTS_PATH = "results/results.json"


@dataclass(frozen=True)
class Difficulty:
    """Параметры уровня сложности.

    Attributes:
        ball_speed: Скорость мяча, пикселей в секунду.
        paddle_width: Ширина платформы.
        lives: Количество жизней.
        rows: Количество рядов кирпичей.
    """

    ball_speed: float
    paddle_width: int
    lives: int
    rows: int


DIFFICULTIES: dict[str, Difficulty] = {
    "easy": Difficulty(300, 160, 5, 3),
    "normal": Difficulty(370, 130, 3, 4),
    "hard": Difficulty(450, 100, 2, 5),
}


@dataclass
class GameConfig:
    """Настройки, выбранные игроком при запуске.

    Attributes:
        player: Имя игрока.
        difficulty: Ключ из ``DIFFICULTIES``.
        speed: Множитель скорости мяча.
        lives: Количество жизней или ``None`` (по сложности).
    """

    player: str = "Player"
    difficulty: str = "normal"
    speed: float = 1.0
    lives: int | None = None
