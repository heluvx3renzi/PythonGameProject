import unittest

from game.ball import TOP_WALL, Ball
from game.level import Brick, Level
from game.paddle import Paddle
from game.settings import WIDTH


class TestPaddle(unittest.TestCase):
    def test_stops_at_left_edge(self):
        paddle = Paddle(100)
        paddle.move(-1, 10)
        self.assertEqual(paddle.x, 0)

    def test_stops_at_right_edge(self):
        paddle = Paddle(100)
        paddle.move(1, 10)
        self.assertEqual(paddle.x, WIDTH - 100)


class TestBall(unittest.TestCase):
    def setUp(self):
        self.ball = Ball(100)

    def test_launch_goes_up(self):
        self.ball.launch(0)
        self.assertAlmostEqual(self.ball.vy, -100)

    def test_bounces_from_walls_and_ceiling(self):
        for x, vx in ((0, -50), (WIDTH, 50)):
            self.ball.x, self.ball.y, self.ball.vx = x, 200, vx
            self.ball.move(0.1)
            self.assertEqual(self.ball.vx, -vx)
        self.ball.y, self.ball.vy = TOP_WALL, -50
        self.ball.move(0.1)
        self.assertEqual(self.ball.vy, 50)

    def test_overlap(self):
        self.assertTrue(self.ball.overlaps(5, -5, 10, 10))
        self.assertFalse(self.ball.overlaps(50, 50, 10, 10))


class TestLevel(unittest.TestCase):
    def test_size_and_removal(self):
        level = Level(2, 3)
        level.remove(next(iter(level)))
        self.assertEqual(len(level), 5)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Level(0)

    def test_star_gives_double_points(self):
        self.assertEqual(Brick(0, 0, 0, star=True).points, 20)
        self.assertEqual(Brick(0, 0, 0).points, 10)
