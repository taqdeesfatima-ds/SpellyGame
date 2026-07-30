import tkinter as tk
from tkinter import messagebox

from database import Database
from utils import load_words
from game import SpellyGame


class SpellyGUI:

    def __init__(self):

        # Database
        self.db = Database()

        # Game
        self.words = load_words()
        self.game = SpellyGame(self.words)

        # Window
        self.root = tk.Tk()
        self.root.title("Spelly Game  Word Challenge")
        self.root.geometry("950x700")
        self.root.configure(bg="#F1EDEC")
        self.root.resizable(False, False)

        # ===========================
        # TITLE
        # ===========================

        tk.Label(
            self.root,
            text="SPELLY GAME",
            font=("Arial", 24, "bold"),
            bg="#E8F6F3",
            fg="darkblue"
        ).pack(pady=10)

        # ===========================
        # INPUT FRAME
        # ===========================

        input_frame = tk.Frame(self.root, bg="#E8F6F3")
        input_frame.pack(pady=10)

        tk.Label(
            input_frame,
            text="Word",
            font=("Arial", 12),
            bg="#E8F6F3"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.word_entry = tk.Entry(input_frame, width=30, font=("Arial", 12))
        self.word_entry.grid(row=0, column=1)

        tk.Label(
            input_frame,
            text="Hint",
            font=("Arial", 12),
            bg="#E8F6F3"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.hint_entry = tk.Entry(input_frame, width=30, font=("Arial", 12))
        self.hint_entry.grid(row=1, column=1)

        # ===========================
        # SCORE
        # ===========================

        self.score_label = tk.Label(
            self.root,
            text="Score : 0",
            font=("Arial", 15, "bold"),
            bg="#E8F6F3",
            fg="green"
        )

        self.score_label.pack(pady=10)

        # ===========================
        # BUTTON FRAME
        # ===========================

        button_frame = tk.Frame(self.root, bg="#E8F6F3")
        button_frame.pack(pady=10)

        self.add_btn = tk.Button(
            button_frame,
            text="Add",
            width=12,
            bg="#2ECC71",
            fg="white",
            command=self.add_word
        )
        self.add_btn.grid(row=0, column=0, padx=5)

        self.view_btn = tk.Button(
            button_frame,
            text="View",
            width=12,
            bg="#3498DB",
            command=self.view_words
        )
        self.view_btn.grid(row=0, column=1, padx=5)

        self.update_btn = tk.Button(
            button_frame,
            text="Update",
            width=12,
            bg="#B012F3",
            fg="white",
            command=self.update_word
        )
        self.update_btn.grid(row=0, column=2, padx=5)

        self.delete_btn = tk.Button(
            button_frame,
            text="Delete",
            width=12,
            bg="#E74C3C",
            fg="white",
            command=self.delete_word
        )
        self.delete_btn.grid(row=0, column=3, padx=5)

        self.play_btn = tk.Button(
            self.root,
            text="Play Game",
            width=20,
            fg="white",
            bg="#27AE60", 
            font=("Arial",12,"bold"),
            command=self.start_game
       )
        self.play_btn.pack(pady=10)

        # ===========================
        # GAME SECTION
        # ===========================

        tk.Label(
            self.root,
            text="GAME",
            font=("Arial", 16, "bold"),
            bg="#E8F6F3",
            fg="darkblue"
        ).pack()

        self.current_word = tk.Label(
            self.root,
            text="Current Word : None",
            font=("Arial", 12),
            bg="#E8F6F3"
        )

        self.current_word.pack()

        self.next_entry = tk.Entry(
            self.root,
            width=30,
            font=("Arial", 12)
        )

        self.next_entry.pack(pady=5)

        self.submit_btn = tk.Button(
            self.root,
            text="Submit Word",
            width=20,
            fg="white",
            bg="#2980B9",
            font=("Arial",12,"bold"),
            command=self.submit_word
        )
        self.submit_btn.pack(pady=10)

        # ===========================
        # WORD LIST
        # ===========================

        tk.Label(
            self.root,
            text="Saved Words",
            font=("Arial", 15, "bold"),
            bg="#E8F6F3"
        ).pack()

        self.word_list = tk.Listbox(
            self.root,
            width=60,
            height=10,
            font=("Arial", 11)
        )

        self.word_list.pack(pady=10)

        self.view_words()

    def add_word(self):

        word = self.word_entry.get().strip()
        hint = self.hint_entry.get().strip()

        if word == "" or hint == "":
           messagebox.showerror("Error", "Please enter both Word and Hint!")
           return

        success = self.db.add_word(word, hint)

        if success:
           messagebox.showinfo("Success", "Word Added Successfully!")
           self.word_entry.delete(0, tk.END)
           self.hint_entry.delete(0, tk.END)
           self.view_words()
        else:
           messagebox.showerror("Error", "Word already exists!")
   
    def view_words(self):

       self.word_list.delete(0, tk.END)

       words = self.db.view_words()

       if len(words) == 0:
           self.word_list.insert(tk.END, "No Words Found")
           return
 
       for word, hint in words:
            self.word_list.insert(
              tk.END,
              f"{word} - {hint}"
            )

    def update_word(self):

        selected = self.word_list.curselection()

        if not selected:
           messagebox.showerror("Error", "Please select a word.")
           return

        old_data = self.word_list.get(selected[0])

        old_word = old_data.split(" - ")[0]

        new_word = self.word_entry.get().strip()
        new_hint = self.hint_entry.get().strip()

        if new_word == "" or new_hint == "":
           messagebox.showerror("Error", "Enter new Word and Hint.")
           return

        self.db.update_word(old_word, new_word, new_hint)

        messagebox.showinfo("Success", "Word Updated Successfully!")

        self.view_words()

        self.word_entry.delete(0, tk.END)
        self.hint_entry.delete(0, tk.END)


    def delete_word(self):

        selected = self.word_list.curselection()

        if not selected:
           messagebox.showerror("Error", "Please select a word.")
           return

        data = self.word_list.get(selected[0])

        word = data.split(" - ")[0]

        self.db.delete_word(word)

        messagebox.showinfo("Success", "Word Deleted Successfully!")

        self.view_words()    


    def start_game(self):

        word = self.word_entry.get().strip().lower()

        success, message = self.game.start(word)

        if not success:
           messagebox.showerror("Error", message)
           return

        self.current_word.config(
           text=f"Current Word : {self.game.get_current_word()}"
        )

        self.score_label.config(
           text=f"Score : {self.game.get_score()}"
        )

        self.next_entry.delete(0, tk.END)   

        self.word_entry.delete(0, tk.END) 


    def submit_word(self):

        word = self.next_entry.get().strip().lower()

        success, message = self.game.play(word)

        if not success:
            messagebox.showerror("Error", message)
            return
        
        messagebox.showinfo(
           "Correct!",
           "Word Accepted Successfully!"
        )

        self.current_word.config(
            text=f"Current Word : {self.game.get_current_word()}"
        )

        self.score_label.config(
            text=f"Score : {self.game.get_score()}"
        )

        self.next_entry.delete(0, tk.END)
    
    def on_close(self):
        self.db.close()
        self.root.destroy()


    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.mainloop()