import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import time
import threading

class MiniGamesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Games Collection")
        self.root.geometry("400x300")

        # Main Menu Buttons
        tk.Label(self.root, text="Welcome to Mini Games!", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Heads or Tails", command=self.play_heads_or_tails).pack(pady=5)
        tk.Button(self.root, text="Magic 8-Ball", command=self.play_magic_8_ball).pack(pady=5)
        tk.Button(self.root, text="Clicker Game", command=self.play_clicker_game).pack(pady=5)
        tk.Button(self.root, text="Rock-Paper-Scissors", command=self.play_rock_paper_scissors).pack(pady=5)
        tk.Button(self.root, text="Number Guessing", command=self.play_number_guessing).pack(pady=5)
        tk.Button(self.root, text="Help", command=self.show_help).pack(pady=5)
        tk.Button(self.root, text="Exit", command=self.root.quit).pack(pady=5)

    def play_heads_or_tails(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Heads or Tails")
        game_window.geometry("300x200")

        tk.Label(game_window, text="Guess Heads or Tails!", font=("Arial", 12)).pack(pady=10)

        def flip_coin(guess):
            coin = random.choice(['heads', 'tails'])
            result = "You win!" if guess == coin else "You lose!"
            messagebox.showinfo("Result", f"The coin landed on: {coin}\n{result}")

        tk.Button(game_window, text="Heads", command=lambda: flip_coin('heads')).pack(pady=5)
        tk.Button(game_window, text="Tails", command=lambda: flip_coin('tails')).pack(pady=5)
        tk.Button(game_window, text="Quit", command=game_window.destroy).pack(pady=5)

    def play_magic_8_ball(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Magic 8-Ball")
        game_window.geometry("300x200")

        tk.Label(game_window, text="Ask a yes/no question:", font=("Arial", 12)).pack(pady=10)

        question_entry = tk.Entry(game_window, width=30)
        question_entry.pack(pady=5)

        answers = [
            "It is certain.", "It is decidedly so.", "Without a doubt.",
            "Yes - definitely.", "You may rely on it.", "As I see it, yes.",
            "Most likely.", "Outlook good.", "Yes.", "Signs point to yes.",
            "Reply hazy, try again.", "Ask again later.", "Better not tell you now.",
            "Cannot predict now.", "Concentrate and ask again.", "Don't count on it.",
            "My reply is no.", "My sources say no.", "Outlook not so good.",
            "Very doubtful."
        ]

        def ask():
            question = question_entry.get().strip()
            if not question:
                messagebox.showwarning("Input Error", "You need to ask a question!")
                return
            answer = random.choice(answers)
            messagebox.showinfo("Magic 8-Ball Says", answer)
            question_entry.delete(0, tk.END)

        tk.Button(game_window, text="Ask", command=ask).pack(pady=5)
        tk.Button(game_window, text="Quit", command=game_window.destroy).pack(pady=5)

    def play_clicker_game(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Clicker Game")
        game_window.geometry("300x250")

        points = tk.IntVar(value=0)
        auto_clickers = tk.IntVar(value=0)
        running = True

        tk.Label(game_window, text="Points:", font=("Arial", 12)).pack(pady=5)
        points_label = tk.Label(game_window, textvariable=points, font=("Arial", 14))
        points_label.pack(pady=5)

        tk.Label(game_window, text="Auto-Clickers:", font=("Arial", 12)).pack(pady=5)
        auto_label = tk.Label(game_window, textvariable=auto_clickers, font=("Arial", 14))
        auto_label.pack(pady=5)

        def click():
            points.set(points.get() + 1)

        def upgrade():
            if points.get() >= 10:
                points.set(points.get() - 10)
                auto_clickers.set(auto_clickers.get() + 1)
            else:
                messagebox.showwarning("Insufficient Points", "Need 10 points to upgrade!")

        def auto_click_loop():
            while running:
                if auto_clickers.get() > 0:
                    points.set(points.get() + auto_clickers.get())
                time.sleep(1)

        threading.Thread(target=auto_click_loop, daemon=True).start()

        tk.Button(game_window, text="Click!", command=click).pack(pady=5)
        tk.Button(game_window, text="Upgrade (10 pts)", command=upgrade).pack(pady=5)
        tk.Button(game_window, text="Quit", command=lambda: self.quit_clicker(game_window, running)).pack(pady=5)

    def quit_clicker(self, window, running):
        running = False  # Stop the loop
        window.destroy()

    def play_rock_paper_scissors(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Rock-Paper-Scissors")
        game_window.geometry("300x200")

        tk.Label(game_window, text="Choose your move!", font=("Arial", 12)).pack(pady=10)

        choices = ['rock', 'paper', 'scissors']

        def play(choice):
            computer_choice = random.choice(choices)
            if choice == computer_choice:
                result = "It's a tie!"
            elif (choice == 'rock' and computer_choice == 'scissors') or \
                 (choice == 'scissors' and computer_choice == 'paper') or \
                 (choice == 'paper' and computer_choice == 'rock'):
                result = "You win!"
            else:
                result = "You lose!"
            messagebox.showinfo("Result", f"Computer chose: {computer_choice}\n{result}")

        tk.Button(game_window, text="Rock", command=lambda: play('rock')).pack(pady=5)
        tk.Button(game_window, text="Paper", command=lambda: play('paper')).pack(pady=5)
        tk.Button(game_window, text="Scissors", command=lambda: play('scissors')).pack(pady=5)
        tk.Button(game_window, text="Quit", command=game_window.destroy).pack(pady=5)

    def play_number_guessing(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Number Guessing")
        game_window.geometry("300x200")

        number = random.randint(1, 100)
        attempts = 0

        tk.Label(game_window, text="Guess a number between 1 and 100:", font=("Arial", 12)).pack(pady=10)

        guess_entry = tk.Entry(game_window, width=10)
        guess_entry.pack(pady=5)

        result_label = tk.Label(game_window, text="", font=("Arial", 12))
        result_label.pack(pady=5)

        def guess():
            nonlocal attempts
            try:
                user_guess = int(guess_entry.get())
                attempts += 1
                if user_guess < number:
                    result_label.config(text="Too low!")
                elif user_guess > number:
                    result_label.config(text="Too high!")
                else:
                    messagebox.showinfo("Congratulations!", f"You got it in {attempts} attempts!")
                    game_window.destroy()
                guess_entry.delete(0, tk.END)
            except ValueError:
                messagebox.showwarning("Input Error", "Enter a valid number!")

        tk.Button(game_window, text="Guess", command=guess).pack(pady=5)
        tk.Button(game_window, text="Quit", command=game_window.destroy).pack(pady=5)

    def show_help(self):
        help_window = tk.Toplevel(self.root)
        help_window.title("Help")
        help_window.geometry("400x300")

        tk.Label(help_window, text="Select a game for instructions:", font=("Arial", 12)).pack(pady=10)

        def show_instructions(game):
            instructions = {
                "Heads or Tails": "Guess 'Heads' or 'Tails' before the coin flip.",
                "Magic 8-Ball": "Ask a yes/no question. Get a random mystical answer.",
                "Clicker Game": "Click to gain points. Buy upgrades for auto-clickers (cost 10 points).",
                "Rock-Paper-Scissors": "Choose 'Rock', 'Paper', or 'Scissors'. Beat the computer!",
                "Number Guessing": "Guess a number between 1 and 100. Get hints if too high/low."
            }
            messagebox.showinfo(f"{game} Instructions", instructions.get(game, "No instructions available."))

        tk.Button(help_window, text="Heads or Tails", command=lambda: show_instructions("Heads or Tails")).pack(pady=5)
        tk.Button(help_window, text="Magic 8-Ball", command=lambda: show_instructions("Magic 8-Ball")).pack(pady=5)
        tk.Button(help_window, text="Clicker Game", command=lambda: show_instructions("Clicker Game")).pack(pady=5)
        tk.Button(help_window, text="Rock-Paper-Scissors", command=lambda: show_instructions("Rock-Paper-Scissors")).pack(pady=5)
        tk.Button(help_window, text="Number Guessing", command=lambda: show_instructions("Number Guessing")).pack(pady=5)
        tk.Button(help_window, text="Close", command=help_window.destroy).pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniGamesApp(root)
    root.mainloop()