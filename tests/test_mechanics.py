import unittest

from game.level import Brick
from game.mechanics import Session, State
from game.settings import HEIGHT, GameConfig


class TestSession(unittest.TestCase):
    def setUp(self):
        self.game = Session(GameConfig(lives=2))

    def place_ball(self, x, y, vx, vy):
        ball = self.game.ball
        ball.x, ball.y, ball.vx, ball.vy = x, y, vx, vy
        ball.launched = True

    def test_ball_follows_paddle_before_launch(self):
        self.game.update(1, 0.1)
        self.assertEqual(self.game.ball.x, self.game.paddle.center)

    def test_launch(self):
        self.game.launch()
        self.assertTrue(self.game.ball.launched)

    def test_paddle_bounce(self):
        paddle = self.game.paddle
        self.place_ball(paddle.center + 30, paddle.y - 10, 0, 300)
        self.game.update(0, 0.02)
        self.assertLess(self.game.ball.vy, 0)
        self.assertGreater(self.game.ball.vx, 0)

    def test_brick_hit_adds_score_and_wins(self):
        self.game.level.bricks = [Brick(100, 100, 0)]
        self.place_ball(130, 140, 0, -300)
        self.game.update(0, 0.05)
        self.assertEqual(self.game.score, 10)
        self.assertIs(self.game.state, State.WON)

    def test_side_hit_changes_vx(self):
        self.game.level.bricks = [Brick(100, 100, 0), Brick(500, 100, 0)]
        self.place_ball(90, 113, 300, 0)
        self.game.update(0, 0.01)
        self.assertLess(self.game.ball.vx, 0)

    def test_losing_all_lives(self):
        for _ in range(2):
            self.place_ball(50, HEIGHT + 20, 0, 100)
            self.game.update(0, 0.02)
        self.assertIs(self.game.state, State.LOST)
        self.game.update(1, 1)
        self.assertEqual(self.game.lives, 0)
