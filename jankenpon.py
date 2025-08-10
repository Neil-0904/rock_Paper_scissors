import tkinter as tk
from tkinter import messagebox

class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock, Paper, Scissors (Rule-Based, 3 Rounds)")
        self.player_history = []
        self.player_score = 0
        self.computer_score = 0
        self.round_number = 1
        self.total_rounds = 3

        self.status_label = tk.Label(root, text="Welcome! Choose your move.", font=('Arial', 14))
        self.status_label.pack(pady=10)

        self.score_label = tk.Label(root, text="Player: 0 | Computer: 0 | Round: 1/3", font=('Arial', 12))
        self.score_label.pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=15)

        self.rock_btn = tk.Button(btn_frame, text="Rock", width=10, command=lambda: self.play_round("rock"))
        self.rock_btn.grid(row=0, column=0, padx=10)

        self.paper_btn = tk.Button(btn_frame, text="Paper", width=10, command=lambda: self.play_round("paper"))
        self.paper_btn.grid(row=0, column=1, padx=10)

        self.scissors_btn = tk.Button(btn_frame, text="Scissors", width=10, command=lambda: self.play_round("scissors"))
        self.scissors_btn.grid(row=0, column=2, padx=10)

    def get_computer_move(self):
        if not self.player_history:
            return "rock"
        last_player_move = self.player_history[-1]
        if last_player_move == "rock":
            return "paper"
        elif last_player_move == "paper":
            return "scissors"
        else:
            return "rock"

    def decide_winner(self, player, computer):
        if player == computer:
            return "tie"
        elif (player == 'rock' and computer == 'scissors') or \
             (player == 'scissors' and computer == 'paper') or \
             (player == 'paper' and computer == 'rock'):
            return "player"
        else:
            return "computer"

    def play_round(self, player_move):
        if self.round_number > self.total_rounds:
            return

        computer_move = self.get_computer_move()
        result = self.decide_winner(player_move, computer_move)
        self.player_history.append(player_move)

        round_msg = f"Round {self.round_number}: You played {player_move.capitalize()}, Computer played {computer_move.capitalize()}."
        if result == "tie":
            round_msg += " It's a tie!"
        elif result == "player":
            round_msg += " You win this round!"
            self.player_score += 1
        else:
            round_msg += " Computer wins this round!"
            self.computer_score += 1

        self.status_label.config(text=round_msg)
        self.score_label.config(text=f"Player: {self.player_score} | Computer: {self.computer_score} | Round: {self.round_number}/3")
        self.round_number += 1

        if self.round_number > self.total_rounds:
            self.show_final_result()

    def show_final_result(self):
        if self.player_score > self.computer_score:
            final_msg = "Congratulations, you are the overall winner!"
        elif self.computer_score > self.player_score:
            final_msg = "Computer is the overall winner. Better luck next time!"
        else:
            final_msg = "It's an overall tie!"
        messagebox.showinfo("Game Over", f"Final Score:\nYou: {self.player_score}\nComputer: {self.computer_score}\n\n{final_msg}")
        self.status_label.config(text="Game Over! Restart the program to play again.")
        self.rock_btn.config(state=tk.DISABLED)
        self.paper_btn.config(state=tk.DISABLED)
        self.scissors_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissors(root)
    root.mainloop()