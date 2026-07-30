import sqlite3


class Database:

    def __init__(self):
        self.conn = sqlite3.connect("words.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS words(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT UNIQUE NOT NULL,
            hint TEXT NOT NULL
        )
        """)
        self.conn.commit()

    def add_word(self, word, hint):

        try:
            self.cursor.execute(
                "INSERT INTO words(word,hint) VALUES(?,?)",
                (word.lower(), hint)
            )

            self.conn.commit()
            return True

        except sqlite3.IntegrityError:
            return False

    def view_words(self):

        self.cursor.execute(
            "SELECT word,hint FROM words"
        )

        return self.cursor.fetchall()

    def update_word(self, old_word, new_word, new_hint):

        self.cursor.execute(
            """
            UPDATE words
            SET word=?, hint=?
            WHERE word=?
            """,
            (new_word.lower(), new_hint, old_word.lower())
        )

        self.conn.commit()

        return self.cursor.rowcount

    def delete_word(self, word):

        self.cursor.execute(
            "DELETE FROM words WHERE word=?",
            (word.lower(),)
        )

        self.conn.commit()

        return self.cursor.rowcount

    def close(self):
        self.conn.close()