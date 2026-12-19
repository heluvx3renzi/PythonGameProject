"""Отрисовка новогоднего оформления средствами pygame.draw."""

import math
import random

import pygame

from game.settings import HEIGHT, WIDTH

NIGHT_TOP, NIGHT_BOTTOM = (62, 45, 82), (150, 104, 148)
PINK, DEEP_PINK = (240, 150, 185), (196, 92, 138)
LIGHT_PINK, CREAM = (250, 205, 221), (255, 240, 225)
PLUM, SNOW = (92, 56, 92), (250, 232, 242)
GOLD = (255, 214, 140)
BRICK_COLORS = (PINK, LIGHT_PINK, (216, 112, 152), CREAM)


def font(size: int) -> pygame.font.Font:
    """Встроенный шрифт pygame нужного размера."""
    return pygame.font.Font(None, size)


def text(screen: pygame.Surface, message: str, size: int,
         center: tuple[float, float], color: tuple = CREAM) -> None:
    """Написать строку с центром в заданной точке."""
    image = font(size).render(message, True, color)
    screen.blit(image, image.get_rect(center=center))


def star(screen: pygame.Surface, x: float, y: float, radius: float,
         color: tuple = GOLD) -> None:
    """Нарисовать пятиконечную звезду."""
    points = []
    for i in range(10):
        angle = math.pi * i / 5 - math.pi / 2
        length = radius if i % 2 == 0 else radius * 0.45
        points.append((x + length * math.cos(angle),
                       y + length * math.sin(angle)))
    pygame.draw.polygon(screen, color, points)


def heart(screen: pygame.Surface, x: float, y: float) -> None:
    """Нарисовать сердечко жизни."""
    pygame.draw.circle(screen, DEEP_PINK, (x - 5, y - 3), 6)
    pygame.draw.circle(screen, DEEP_PINK, (x + 5, y - 3), 6)
    pygame.draw.polygon(screen, DEEP_PINK,
                        [(x - 11, y - 1), (x + 11, y - 1), (x, y + 11)])


def _tree(screen: pygame.Surface, x: int, base: int, size: float) -> None:
    for level in range(4):
        half = (105 - level * 20) * size
        bottom = base - level * 55 * size
        pygame.draw.polygon(
            screen, (86 + level * 8, 96 + level * 8, 110),
            [(x - half, bottom), (x + half, bottom),
             (x, bottom - 95 * size)])
        for i in range(-2, 3):
            pygame.draw.circle(screen, (GOLD, PINK)[(i + level) % 2],
                               (x + i * half / 3, bottom - 14 - abs(i)), 4)
    star(screen, x, base - 265 * size, 20 * size)


def _gift(screen: pygame.Surface, x: int, y: int, w: int, h: int) -> None:
    pygame.draw.rect(screen, LIGHT_PINK, (x, y, w, h), border_radius=4)
    pygame.draw.rect(screen, DEEP_PINK, (x + w // 2 - 4, y, 8, h))
    for side in (-1, 1):
        pygame.draw.ellipse(screen, DEEP_PINK,
                            (x + w // 2 - 9 + side * 9, y - 10, 18, 11))


def _cat(screen: pygame.Surface, x: int, y: int) -> None:
    fur = (244, 218, 224)
    pygame.draw.ellipse(screen, fur, (x - 20, y + 10, 100, 45))
    pygame.draw.circle(screen, fur, (x, y), 30)
    pygame.draw.polygon(screen, PINK, [(x - 26, y - 14), (x + 26, y - 14),
                                       (x + 18, y - 52)])
    pygame.draw.circle(screen, SNOW, (x + 20, y - 52), 8)
    pygame.draw.rect(screen, SNOW, (x - 29, y - 22, 58, 11),
                     border_radius=5)
    for side in (-12, 12):
        pygame.draw.arc(screen, PLUM, (x + side - 7, y - 5, 14, 10),
                        math.pi, 2 * math.pi, 2)
    pygame.draw.circle(screen, DEEP_PINK, (x, y + 10), 3)
    pygame.draw.rect(screen, DEEP_PINK, (x - 22, y + 24, 44, 9),
                     border_radius=4)


def make_background() -> pygame.Surface:
    """Один раз нарисовать ночной фон и вернуть готовую поверхность."""
    surface = pygame.Surface((WIDTH, HEIGHT))
    top, bottom = pygame.Color(*NIGHT_TOP), pygame.Color(*NIGHT_BOTTOM)
    for y in range(HEIGHT):
        pygame.draw.line(surface, top.lerp(bottom, y / HEIGHT),
                         (0, y), (WIDTH, y))
    rng = random.Random(2027)
    for _ in range(70):
        pygame.draw.circle(surface, SNOW, (rng.randrange(WIDTH),
                           rng.randrange(380)), rng.choice((1, 1, 2)))
    for x in range(250, WIDTH, 85):
        height = rng.randint(70, 140)
        pygame.draw.polygon(surface, (112, 80, 122),
                            [(x - 45, 500), (x + 45, 500), (x, 500 - height)])
    pygame.draw.rect(surface, (135, 80, 116), (770, 440, 100, 60))
    pygame.draw.polygon(surface, SNOW, [(755, 445), (820, 395), (885, 445)])
    for x in (785, 835):
        pygame.draw.rect(surface, GOLD, (x, 458, 18, 20))
    for x in range(-60, WIDTH, 190):
        pygame.draw.ellipse(surface, (222, 184, 214), (x, 495, 300, 110))
    _tree(surface, 100, 490, 1.15)
    _cat(surface, 185, 468)
    _gift(surface, 20, 470, 62, 52)
    _gift(surface, 880, 472, 58, 48)
    return surface


def draw_snow(screen: pygame.Surface, time: float) -> None:
    """Нарисовать падающий снег."""
    for i in range(45):
        x = (i * 137 + 18 * math.sin(time + i)) % WIDTH
        y = (i * 89 + time * (20 + i % 4 * 9)) % HEIGHT
        pygame.draw.circle(screen, SNOW, (x, y), 1 + i % 2)


def pill(screen: pygame.Surface, rect: tuple, label: str = "") -> None:
    """Нарисовать розовую плашку с подписью."""
    pygame.draw.rect(screen, LIGHT_PINK, rect, border_radius=18)
    pygame.draw.rect(screen, DEEP_PINK, rect, 2, border_radius=18)
    if label:
        text(screen, label, 30, pygame.Rect(rect).center, PLUM)


def candy_paddle(screen: pygame.Surface, rect: pygame.Rect) -> None:
    """Нарисовать платформу-леденец в полоску."""
    stripes = pygame.Surface(rect.size, pygame.SRCALPHA)
    stripes.fill(CREAM)
    for x in range(-rect.height, rect.width, 22):
        pygame.draw.line(stripes, DEEP_PINK, (x, rect.height), (x + 18, 0), 9)
    mask = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(mask, "white", mask.get_rect(), border_radius=9)
    stripes.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    screen.blit(stripes, rect)
    pygame.draw.rect(screen, PLUM, rect, 2, border_radius=9)
