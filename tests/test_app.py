import contextlib
import io
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import pygame

import main
from game.app import PAUSE_BUTTON, App, Screen
from game.mechanics import State
from game.settings import GameConfig
from game.storage import ResultStorage


def key(code):
    return pygame.event.Event(pygame.KEYDOWN, key=code)


class TestArguments(unittest.TestCase):
    def test_values(self):
        config = main.parse_args(["--player", "Alex", "--difficulty", "hard",
                                  "--speed", "1.5", "--lives", "4"])
        self.assertEqual(config, GameConfig("Alex", "hard", 1.5, 4))

    def test_wrong_speed(self):
        for value in ("abc", "9"):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    main.parse_args(["--speed", value])

    def test_script_entry_point(self):
        with mock.patch("game.app.App") as app, \
                mock.patch("sys.argv", ["main.py"]):
            runpy.run_module("main", run_name="__main__")
        app.return_value.run.assert_called_once()

    def test_main_runs_app(self):
        with mock.patch("main.App") as app, \
                mock.patch("sys.argv", ["main.py"]):
            main.main()
        app.return_value.run.assert_called_once()


class TestApp(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.storage = ResultStorage(Path(folder.name) / "r.json")
        self.app = App(GameConfig("Test"), self.storage)

    def test_screens_and_pause(self):
        self.app.draw()
        self.app.handle_event(key(pygame.K_SPACE))
        self.app.handle_event(key(pygame.K_SPACE))
        self.assertTrue(self.app.session.ball.launched)
        self.app.handle_event(key(pygame.K_p))
        self.assertIs(self.app.screen, Screen.PAUSE)
        self.app.draw()
        self.app.handle_event(pygame.event.Event(
            pygame.MOUSEBUTTONDOWN, button=1, pos=PAUSE_BUTTON.center))
        self.assertIs(self.app.screen, Screen.GAME)

    def test_finished_game_is_saved(self):
        for state in (State.WON, State.LOST):
            self.app.start()
            self.app.session.state = state
            self.app.update(0, 0.01)
            self.assertIs(self.app.screen, Screen.END)
            self.app.draw()
        self.assertEqual([r["attempt"] for r in self.storage.load()], [1, 2])

    def test_quit_saves_unfinished_game(self):
        self.app.start()
        self.app.update(0, 0.1)
        self.app.handle_event(key(pygame.K_ESCAPE))
        self.assertFalse(self.app.running)
        self.assertEqual(len(self.storage.load()), 1)

    def test_broken_results_do_not_crash(self):
        self.storage.path.write_text("bad", encoding="utf-8")
        app = App(GameConfig(), self.storage)
        app.save_result()
        self.assertIn("Ошибка", app.message)
        self.assertEqual(self.storage.path.read_text(encoding="utf-8"), "bad")

    def test_run_loop(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        self.app.run()
        self.assertFalse(self.app.running)
