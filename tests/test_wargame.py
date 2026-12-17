import contextlib
import io
import unittest
from unittest.mock import patch

import mk_wargame as game


class WargameTests(unittest.TestCase):
    def play(self, function, answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(output):
            result = function()
        return result, output.getvalue()

    def test_port_and_invalid_input(self):
        result, output = self.play(game.play_level_1, ["nope", "22"])
        self.assertTrue(result)
        self.assertIn("whole number", output)
        for port in ("80", "443", "2220"):
            with self.subTest(port=port):
                self.assertFalse(self.play(game.play_level_1, [port])[0])

    def test_terminal_key_is_case_sensitive(self):
        self.assertTrue(self.play(game.play_level_2, ["--MUr_SRE_sIs--"])[0])
        self.assertFalse(self.play(game.play_level_2, ["wrong"])[0])

    def test_rogue_process(self):
        self.assertTrue(self.play(game.play_level_3, ["9945", "9"])[0])
        self.assertFalse(self.play(game.play_level_3, ["1", "9"])[0])
        self.assertFalse(self.play(game.play_level_3, ["9945", "15"])[0])

    def test_full_game_and_early_failure(self):
        result, output = self.play(game.run_game, ["22", "--MUr_SRE_sIs--", "9945", "9"])
        self.assertTrue(result)
        self.assertIn("CONGRATULATIONS", output)
        result, output = self.play(game.run_game, ["80"])
        self.assertFalse(result)
        self.assertIn("GAME OVER", output)
        self.assertNotIn("LEVEL 2", output)

    def test_replay_and_clean_exit(self):
        _, output = self.play(game.main, ["80", "maybe", "y", "80", "n"])
        self.assertEqual(output.count("[GAME OVER]"), 2)
        self.assertIn("Please enter y or n", output)
        _, output = self.play(game.main, [EOFError()])
        self.assertIn("Signing off", output)


if __name__ == "__main__":
    unittest.main()
