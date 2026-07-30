def load_words():

    with open("wordlist.txt", "r") as file:
        words = file.read().splitlines()

    return [word.lower() for word in words]


def is_valid_word(word, words):

    return word.lower() in words