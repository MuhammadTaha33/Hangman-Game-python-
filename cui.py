import tkinter as tk
from tkinter import messagebox
import random


WORD_LIST = [
    "python", "hangman", "coding", "laptop", "keyboard",
    "program", "function", "variable", "debug", "internet"
]
MAX_ATTEMPTS = 6
INITIAL_REVEAL = 2

class HangmanGame:
    def __init__(self):
        self.secret_word = random.choice(WORD_LIST)
        self.guessed_letters = self.reveal_initial_letters()
        self.wrong_guesses = []

    def reveal_initial_letters(self):
        unique_letters = list(set(self.secret_word))
        revealed = random.sample(unique_letters, min(INITIAL_REVEAL, len(unique_letters)))
        return revealed

    def get_display_word(self):
        return " ".join([letter if letter in self.guessed_letters else "_" for letter in self.secret_word])

    def guess(self, guess_input):
        guess_input = guess_input.lower().strip()
        if not guess_input.isalpha():
            return "invalid"

        if guess_input == self.secret_word:
            self.guessed_letters.extend([c for c in self.secret_word if c not in self.guessed_letters])
            return "win"

        if len(guess_input) == 1:
            if guess_input in self.guessed_letters or guess_input in self.wrong_guesses:
                return "already"

            if guess_input in self.secret_word:
                self.guessed_letters.append(guess_input)
                return "correct"
            else:
                self.wrong_guesses.append(guess_input)
                return "wrong"

        self.wrong_guesses.append(guess_input)
        return "wrongword"

    def is_won(self):
        return all(letter in self.guessed_letters for letter in self.secret_word)

    def is_lost(self):
        return len(self.wrong_guesses) >= MAX_ATTEMPTS

# ------------------- GUI Code -------------------

class HangmanGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.geometry("500x400")

        self.game = HangmanGame()

        self.title_label = tk.Label(root, text="🎮 Hangman", font=("Arial", 20))
        self.title_label.pack(pady=10)

        self.word_label = tk.Label(root, text=self.game.get_display_word(), font=("Consolas", 24))
        self.word_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 16))
        self.entry.pack()

        self.guess_button = tk.Button(root, text="Guess", command=self.process_guess, font=("Arial", 14))
        self.guess_button.pack(pady=5)

        self.info_label = tk.Label(root, text="", font=("Arial", 12))
        self.info_label.pack(pady=5)

        self.wrong_label = tk.Label(root, text="Wrong guesses: ", font=("Arial", 12))
        self.wrong_label.pack(pady=5)

        self.hangman_label = tk.Label(root, text=self.get_hangman_stage(), font=("Courier", 12), justify="left")
        self.hangman_label.pack()

        self.play_again_button = tk.Button(root, text="Play Again", command=self.restart_game, font=("Arial", 12))
        self.play_again_button.pack(pady=10)
        self.play_again_button.pack_forget()

    def get_hangman_stage(self):
        stages = [
            """
               -----
               |   |
               O   |
              /|\\  |
              / \\  |
                   |
            --------
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
              /    |
                   |
            --------
            """,
            """
               -----
               |   |
               O   |
              /|\\  |
                   |
                   |
            --------
            """,
            """
               -----
               |   |
               O   |
              /|   |
                   |
                   |
            --------
            """,
            """
               -----
               |   |
               O   |
               |   |
                   |
                   |
            --------
            """,
            """
               -----
               |   |
               O   |
                   |
                   |
                   |
            --------
            """,
            """
               -----
               |   |
                   |
                   |
                   |
                   |
            --------
            """
        ]
        return stages[len(self.game.wrong_guesses)]

    def process_guess(self):
        guess_input = self.entry.get()
        self.entry.delete(0, tk.END)
        result = self.game.guess(guess_input)

        if result == "invalid":
            self.info_label.config(text=" Please enter a valid letter or word.")
        elif result == "already":
            self.info_label.config(text=" You already guessed that.")
        elif result == "correct":
            self.info_label.config(text=f" '{guess_input}' is correct!")
        elif result == "wrong":
            self.info_label.config(text=f" '{guess_input}' is wrong.")
        elif result == "wrongword":
            self.info_label.config(text=" Wrong full-word guess!")
        elif result == "win":
            self.word_label.config(text=self.game.get_display_word())
            self.end_game(win=True)
            return

        self.word_label.config(text=self.game.get_display_word())
        self.wrong_label.config(text="Wrong guesses: " + ", ".join(self.game.wrong_guesses))
        self.hangman_label.config(text=self.get_hangman_stage())

        if self.game.is_won():
            self.end_game(win=True)
        elif self.game.is_lost():
            self.end_game(win=False)

    def end_game(self, win):
        if win:
            messagebox.showinfo(" You Win!", f"Congratulations! The word was '{self.game.secret_word}'.")
        else:
            messagebox.showinfo(" Game Over", f"You lost! The word was '{self.game.secret_word}'.")
        self.play_again_button.pack()

    def restart_game(self):
        self.game = HangmanGame()
        self.word_label.config(text=self.game.get_display_word())
        self.wrong_label.config(text="Wrong guesses: ")
        self.hangman_label.config(text=self.get_hangman_stage())
        self.info_label.config(text="")
        self.play_again_button.pack_forget()

# ------------------- Run App -------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanGUI(root)
    root.mainloop()
