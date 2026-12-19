"""Окно игры: события, переключение экранов и отрисовка."""

from enum import Enum, auto

import pygame

from game import theme
from game.mechanics import Session, State
from game.settings import (FOUNDERS, FPS, HEIGHT, RESULTS_PATH, WIDTH,
                           GameConfig)
from game.storage import ResultStorage, StorageError

PAUSE_BUTTON = pygame.Rect(896, 12, 44, 42)


class Screen(Enum):
    """Текущий экран приложения."""

    INTRO = auto()
    GAME = auto()
    PAUSE = auto()
    END = auto()


class App:
    """Приложение: связывает партию, отрисовку и сохранение."""

    def __init__(self, config: GameConfig,
                 storage: ResultStorage | None = None) -> None:
        pygame.init()
        pygame.display.set_caption("Dopamine New Year — Breakout")
        self.surface = pygame.display.set_mode((WIDTH, HEIGHT))
        self.background = theme.make_background()
        self.config = config
        self.storage = storage or ResultStorage(RESULTS_PATH)
        self.session = Session(config)
        self.screen = Screen.INTRO
        self.attempts = 0
        self.time = 0.0
        self.running = True
        self.message = ""
        try:
            self.best = self.storage.best_score()
        except StorageError as error:
            self.best = 0
            self.message = str(error)

    def start(self) -> None:
        """Начать новую попытку."""
        self.session = Session(self.config)
        self.attempts += 1
        self.screen = Screen.GAME

    def save_result(self) -> None:
        """Сохранить результат текущей попытки."""
        session = self.session
        self.best = max(self.best, session.score)
        try:
            self.storage.save({
                "player": self.config.player,
                "difficulty": self.config.difficulty,
                "speed": self.config.speed,
                "score": session.score,
                "attempt": self.attempts,
                "bricks_broken": session.bricks_broken,
                "lives_left": session.lives,
                "duration_sec": round(session.duration, 1),
                "won": session.state is State.WON,
            })
            self.message = "Результат сохранён"
        except StorageError as error:
            self.message = str(error)

    def handle_event(self, event: pygame.event.Event) -> None:
        """Обработать одно событие pygame."""
        key = event.key if event.type == pygame.KEYDOWN else None
        click = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if event.type == pygame.QUIT or key == pygame.K_ESCAPE:
            self.quit()
        elif self.screen in (Screen.INTRO, Screen.END):
            if key in (pygame.K_SPACE, pygame.K_RETURN) or click:
                self.start()
        elif key == pygame.K_p or (click
                                   and PAUSE_BUTTON.collidepoint(event.pos)):
            paused = self.screen is Screen.PAUSE
            self.screen = Screen.GAME if paused else Screen.PAUSE
        elif self.screen is Screen.GAME and (key == pygame.K_SPACE or click):
            self.session.launch()

    def quit(self) -> None:
        """Выйти; незаконченная партия тоже сохраняется."""
        if (self.screen in (Screen.GAME, Screen.PAUSE)
                and self.session.duration > 0):
            self.save_result()
        self.running = False

    def update(self, direction: int, dt: float) -> None:
        """Обновить анимацию и партию."""
        self.time += dt
        if self.screen is Screen.GAME:
            self.session.update(direction, dt)
            if self.session.state is not State.PLAYING:
                self.save_result()
                self.screen = Screen.END

    def draw(self) -> None:
        """Нарисовать текущий кадр."""
        surface = self.surface
        surface.blit(self.background, (0, 0))
        theme.draw_snow(surface, self.time)
        if self.screen is Screen.INTRO:
            self._draw_intro()
        else:
            self._draw_game()
            if self.screen is Screen.PAUSE:
                self._draw_panel("Пауза", "P — продолжить")
            elif self.screen is Screen.END:
                won = self.session.state is State.WON
                self._draw_panel(
                    "С Новым годом!" if won else "Игра окончена",
                    f"Счёт: {self.session.score}. Пробел — ещё раз")

    def _draw_panel(self, title: str, hint: str) -> None:
        panel = pygame.Rect(240, 190, 480, 180)
        pygame.draw.rect(self.surface, theme.PLUM, panel, border_radius=24)
        pygame.draw.rect(self.surface, theme.PINK, panel, 3, border_radius=24)
        theme.text(self.surface, title, 58, (480, 240), theme.LIGHT_PINK)
        theme.text(self.surface, hint, 30, (480, 300))
        theme.text(self.surface, self.message, 22, (480, 342))

    def _draw_intro(self) -> None:
        surface = self.surface
        panel = pygame.Rect(230, 45, 500, 380)
        pygame.draw.rect(surface, theme.PLUM, panel, border_radius=28)
        pygame.draw.rect(surface, theme.PINK, panel, 3, border_radius=28)
        theme.text(surface, "Dopamine New Year", 62, (480, 105), theme.PINK)
        theme.text(surface, "Основатели игры", 32, (480, 170))
        for i, name in enumerate(FOUNDERS):
            theme.text(surface, name, 42, (480, 215 + i * 40),
                       theme.LIGHT_PINK)
        theme.pill(surface, (330, 300, 300, 44), "Пробел — играть")
        theme.text(surface, "Стрелки или A D: движение    P: пауза    Esc: выход",
                   23, (480, 375))
        theme.text(surface, self.message, 22, (480, 405))

    def _draw_game(self) -> None:
        surface, session = self.surface, self.session
        theme.pill(surface, (20, 14, 150, 38))
        for i in range(session.lives):
            theme.heart(surface, 48 + i * 25, 31)
        theme.pill(surface, (300, 14, 160, 38), f"SCORE: {session.score}")
        theme.pill(surface, (550, 14, 160, 38),
                   f"BEST: {max(self.best, session.score)}")
        theme.pill(surface, PAUSE_BUTTON)
        for x in (910, 922):
            pygame.draw.rect(surface, theme.PLUM, (x, 23, 6, 20))
        for brick in session.level:
            rect = (brick.x, brick.y, brick.width, brick.height)
            pygame.draw.rect(surface, theme.BRICK_COLORS[brick.color], rect,
                             border_radius=6)
            pygame.draw.rect(surface, theme.DEEP_PINK, rect, 1,
                             border_radius=6)
            if brick.star:
                theme.star(surface, brick.x + 31, brick.y + 13, 9)
        paddle, ball = session.paddle, session.ball
        theme.candy_paddle(surface, pygame.Rect(
            round(paddle.x), paddle.y, paddle.width, paddle.height))
        pygame.draw.circle(surface, theme.PINK, (ball.x, ball.y),
                           ball.radius + 3)
        pygame.draw.circle(surface, "white", (ball.x, ball.y), ball.radius)
        if not ball.launched:
            theme.text(surface, "Пробел — запустить мяч", 28, (480, 390))

    def run(self) -> None:
        """Главный игровой цикл."""
        clock = pygame.time.Clock()
        while self.running:
            dt = min(clock.tick(FPS) / 1000, 0.05)
            for event in pygame.event.get():
                self.handle_event(event)
            keys = pygame.key.get_pressed()
            direction = ((keys[pygame.K_RIGHT] or keys[pygame.K_d])
                         - (keys[pygame.K_LEFT] or keys[pygame.K_a]))
            self.update(direction, dt)
            self.draw()
            pygame.display.flip()
        pygame.quit()
