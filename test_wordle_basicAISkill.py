"""Integration and profiling tests for the Wordle AI guess function."""

import random
import time
import unittest
from pathlib import Path

from wordle import WordleGame, get_AI_guess


WORDLE_DIR = Path(__file__).resolve().parent
MAX_TIMEOUT_SECONDS = 4 * 60


class TestAISkill(unittest.TestCase):
    def setUp(self):
        """Shared setup for all tests"""
        self.secret_words_path = WORDLE_DIR / "word_lists" / "secret_words.txt"
        self.valid_guesses_path = WORDLE_DIR / "word_lists" / "valid_guesses.txt"

        secret_words_file = open(self.secret_words_path)
        self.secret_words = tuple(
            word.strip().upper() for word in secret_words_file if word.strip()
        )
        secret_words_file.close()

        valid_guesses_file = open(self.valid_guesses_path)
        self.valid_guesses = frozenset(
            word.strip().upper() for word in valid_guesses_file if word.strip()
        )
        valid_guesses_file.close()

    def _play_wordle(self, game, secret_word):
        """Run one game using the supplied WordleGame instance."""
        game.secret_word = secret_word
        game.guesses = []
        game.feedback = []
        game.play()
        return game.guesses.copy()

    def _profile(self, game, secret_words, title):
        """Play the supplied game with the given secret words."""
        print(f"\n------------------------{title}----------------------------")
        wins = 0
        total_guesses = 0
        start_time = time.time()

        for secret_word in secret_words:
            guesses = self._play_wordle(game, secret_word)
            self.assertLessEqual(len(guesses), 6, "A game used more than six guesses.")
            for guess in guesses:
                self.assertIsInstance(guess, str, "Returned guesses should be strings.")
                self.assertIn(guess, self.valid_guesses, "Returned guess is not valid.")

            if guesses and guesses[-1] == secret_word:
                wins += 1
            total_guesses += len(guesses)

            elapsed = time.time() - start_time
            self.assertLess(
                elapsed,
                MAX_TIMEOUT_SECONDS,
                f"The test timed out after {MAX_TIMEOUT_SECONDS // 60} minutes. "
                "See if you can improve the efficiency of get_AI_guess.",
            )

        elapsed = time.time() - start_time
        accuracy = wins / len(secret_words) * 100
        print(f"Wins: {wins}/{len(secret_words)} games - {round(accuracy, 2)}%")
        print(f"Time: {round(elapsed, 2)}s", end="")
        if len(secret_words) > 1000:
            print(f" ({round(elapsed / len(secret_words), 4)}s per guess)", end="")
        print("")
        if wins:
            print(
                "Average guesses per game: "
                f"{round(total_guesses / len(secret_words), 2)}"
            )
        else:
            print("Skill (average guesses per win): N/A - NO GAMES WON")

    def test_limited_hard_words(self):
            """Profile the AI against words that are difficult for human players."""
            game = WordleGame(
                valid_guesses_path=self.valid_guesses_path,
                secret_words_path=self.secret_words_path,
                ai=True,
                predetermined=self.secret_words[0],
                suppress_output=True,
            )
            hardest_words = [
                "PARER",
                "ATONE",
                "COYLY",
                "JOKER",
                "JAZZY",
                "CATCH",
                "KAZOO",
                "NANNY",
                "MUMMY",
                "JUDGE",
            ]
            random.shuffle(hardest_words)
            self._profile(game, hardest_words, "10 Hardest Human Words")
    
    def test_secret_words(self):
            """Profile the AI against every word in the secret-word list."""
            game = WordleGame(
                valid_guesses_path=self.valid_guesses_path,
                secret_words_path=self.secret_words_path,
                ai=True,
                predetermined=self.secret_words[0],
                suppress_output=True,
            )
            secret_words = list(self.secret_words)
            random.shuffle(secret_words)
            self._profile(
                game,
                secret_words,
                "Basic AI Profiler: All Wordle secret words",
            )

    def test_valid_guess_bank(self):
        """Profile the AI with a selection of valid guess also eligible as a secret."""
        game = WordleGame(
            valid_guesses_path=self.valid_guesses_path,
            secret_words_path=self.valid_guesses_path,
            ai=True,
            predetermined=self.secret_words[0],
            suppress_output=True,
        )
        secret_words = game.secret_words.copy()
        random.shuffle(secret_words)
        self._profile(
            game,
            random.sample(list(self.valid_guesses), k=len(self.secret_words)), # keep guesses to same length as other test
            "Advanced AI Profiler: All valid guesses can be secret words",
        )


if __name__ == "__main__":
    unittest.main()
