import random
from config import get_random_word, MAX_ATTEMPTS

class HangmanGame:
    def __init__(self, word: str):
        self.word = word.lower()
        self.guessed_letters = set()
        self.attempts_left = MAX_ATTEMPTS

    @staticmethod
    def new_game():
        return HangmanGame(get_random_word())

    def guess(self, letter: str):
        letter = letter.lower()

        if letter in self.guessed_letters:
            return "already"

        self.guessed_letters.add(letter)

        if letter not in self.word:
            self.attempts_left -= 1
            return "wrong"

        return "correct"

    def is_won(self):
        return all(l in self.guessed_letters for l in self.word)

    def is_lost(self):
        return self.attempts_left <= 0

    def masked_word(self):
        return " ".join([l if l in self.guessed_letters else "_" for l in self.word])