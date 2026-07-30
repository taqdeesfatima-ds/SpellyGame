from utils import is_valid_word


class SpellyGame:

    def __init__(self, words):

        self.words = words
        self.used_words = []
        self.current_word = ""
        self.score = 0

    def start(self, word):

        word = word.lower()

        if not is_valid_word(word, self.words):
            return False, "Invalid Word"

        self.current_word = word
        self.used_words = [word]
        self.score = len(word)

        return True, "Game Started"

    def play(self, word):

        word = word.lower()

        if word in self.used_words:
            return False, "Word Already Used"

        if not is_valid_word(word, self.words):
            return False, "Invalid Word"

        if word[0] != self.current_word[-1]:
            return False, f"Word must start with '{self.current_word[-1]}'"

        self.used_words.append(word)

        self.current_word = word

        self.score += len(word)

        return True, "Correct"

    def get_score(self):
        return self.score

    def get_current_word(self):
        return self.current_word