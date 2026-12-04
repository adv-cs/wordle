"""Command-line Wordle game and feedback helpers."""

import random
import time


def get_AI_guess(guesses: list[str], feedback: list[str], secret_words: list, valid_guesses: set[str]) -> str:
    '''Analyzes feedback from previous guesses/feedback (if any) to make a new guess
        
    Args:
        guesses (list): A list of string guesses, which could be empty
        feedback (list): A list of feedback strings, which could be empty
        secret_words (list): A set of potential secret words
        valid_guesses (set): A set of valid AI guesses
    
    Returns:
        str: a valid guess that is exactly 5 uppercase letters
    '''
    ### BEGIN SOLUTION
    return "HELLO"

def get_visual_feedback(feedback: str) -> str:
    """Convert letter-based feedback into colored square indicators.

    Args:
        feedback: A five-character feedback string.
    
    Returns:
        A string of five colored square characters.
    """
    visual = ""
    for letter in feedback:
        if letter.isupper():
            visual += "🟩"
        elif letter.islower():
            visual += "🟨"
        else:
            visual += "⬜"
    return visual


def get_feedback(guess: str, secret_word: str) -> str:
    """
    TODO 1: Add a full docstring (description, args, returns)
    """
    guess = guess.upper()
    secret_word = secret_word.upper()

    # TODO 2: Add a short comment explaining the code below
    feedback = ["-"] * 5

    # TODO 3
    for i, letter in enumerate(guess):
        if letter == secret_word[i]:
            feedback[i] = letter

    # TODO 4
    for i, letter in enumerate(guess):
        if letter != secret_word[i] and letter in secret_word:
            # TODO 5
            if feedback.count(letter) + feedback.count(letter.lower()) < secret_word.count(letter):
                feedback[i] = letter.lower()

    # TODO 6
    return "".join(feedback)


class WordleGame:
    def __init__(self, valid_guesses_path = "word_lists/valid_guesses.txt", secret_words_path = "word_lists/secret_words.txt", ai = False, predetermined = None, suppress_output = False):
        """
        TODO 7: Add a full docstring (description, args, returns)
        """
        with open(valid_guesses_path) as f_valid, open(secret_words_path) as f_secret:
            self.valid_guesses = {word.strip().upper() for word in f_valid}
            self.secret_words = [word.strip().upper() for word in f_secret]

        self.secret_word = predetermined.upper() if predetermined else random.choice(self.secret_words)
        self.guesses = []
        self.feedback = []
        self.ai = ai
        self.suppress_output = suppress_output

    def is_valid_word(self, word):
        """Return whether word is in the accepted guess list."""
        return word in self.valid_guesses

    def display_board(self):
        """Print the guesses and their visual feedback unless output is hidden."""
        if not self.suppress_output:
            print("\n" * 15)
            for i in range(len(self.guesses)):
                print(' ' * 25 + '  '.join(self.guesses[i]))
                print(' ' * 25 + ' '.join(get_visual_feedback(self.feedback[i])))
            print("\n" * (max((5 - len(self.guesses)) * 2, 0)))

    def play(self):
        """Play until the secret word is guessed or six guesses are used."""
        if not self.suppress_output:
            print("\n" * 15 + "Welcome to Wordle!")

        while len(self.guesses) < 6:
            if not self.ai:
                prompt = "" if self.suppress_output else "Enter your guess: "
                guess = input(prompt).strip().upper()
            else:
                guess = get_AI_guess(self.guesses, self.feedback, self.secret_words, self.valid_guesses)
                if not self.suppress_output:
                    time.sleep(0.1)

            if len(guess) != 5:
                if not self.suppress_output:
                    print("Your guess must be 5 letters - try again.")
                continue
            elif not self.is_valid_word(guess):
                if not self.suppress_output:
                    print("Invalid word - try again")
                continue

            self.guesses.append(guess)
            self.feedback.append(get_feedback(guess, self.secret_word))

            self.display_board()

            if guess == self.secret_word:
                break

        if not self.suppress_output:
            if self.guesses[-1] == self.secret_word:
                print(f"You correctly guessed the word in {len(self.guesses)} attempts!")
            else:
                print(f"The word was {self.secret_word} - better luck next time.")


if __name__ == "__main__":
    while True:
        print("\n" * 15 + "Welcome to Wordle! Would you like to play, or do you want to watch the AI play?")
        ai_input = input("Type 'AI' to watch the AI play, or hit return to play as yourself: ")
        use_ai = ai_input.strip().lower() == 'ai'

        game = WordleGame(ai=use_ai)
        game.play()

        play_again = input("Play again? (y/n) ")
        if play_again.strip().lower() != 'y':
            break