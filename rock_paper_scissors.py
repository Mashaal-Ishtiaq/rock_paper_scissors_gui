import random
import tkinter as tk

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif ((player == 'rock' and computer == 'scissors') or
          (player == 'paper' and computer == 'rock') or
          (player == 'scissors' and computer == 'paper')):
        return 'player'
    else:
        return 'computer'

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.configure(bg="#222831")
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0  # Added tie score

        self.label = tk.Label(root, text="Choose your move:", font=("Arial", 16, "bold"), bg="#222831", fg="#FFD369")
        self.label.pack(pady=15)

        self.result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#222831")
        self.result_label.pack(pady=8)

        self.score_label = tk.Label(root, text="Score - You: 0, Computer: 0, Ties: 0", font=("Arial", 13), bg="#222831", fg="#EEEEEE")
        self.score_label.pack(pady=8)

        btn_frame = tk.Frame(root, bg="#222831")
        btn_frame.pack(pady=15)

        self.rock_btn = tk.Button(btn_frame, text="Rock", width=12, font=("Arial", 12, "bold"),
                                 bg="#393E46", fg="#FFD369", activebackground="#FFD369", activeforeground="#393E46",
                                 command=lambda: self.play('rock'))
        self.rock_btn.grid(row=0, column=0, padx=8)

        self.paper_btn = tk.Button(btn_frame, text="Paper", width=12, font=("Arial", 12, "bold"),
                                 bg="#00ADB5", fg="#EEEEEE", activebackground="#EEEEEE", activeforeground="#00ADB5",
                                 command=lambda: self.play('paper'))
        self.paper_btn.grid(row=0, column=1, padx=8)

        self.scissors_btn = tk.Button(btn_frame, text="Scissors", width=12, font=("Arial", 12, "bold"),
                                 bg="#FFD369", fg="#393E46", activebackground="#393E46", activeforeground="#FFD369",
                                 command=lambda: self.play('scissors'))
        self.scissors_btn.grid(row=0, column=2, padx=8)

        tk.Button(root, text="Quit", width=10, font=("Arial", 11, "bold"),
                  bg="#393E46", fg="#FFD369", activebackground="#FFD369", activeforeground="#393E46",
                  command=root.quit).pack(pady=15)

    def play(self, player_choice):
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)
        if winner == 'player':
            self.player_score += 1
            result = f"You win! Computer chose {computer_choice}."
            color = "#00FF00"
        elif winner == 'computer':
            self.computer_score += 1
            result = f"Computer wins! Computer chose {computer_choice}."
            color = "#FF4444"
        else:
            self.tie_score += 1
            result = f"It's a tie! Computer also chose {computer_choice}."
            color = "#FFD369"
        self.result_label.config(text=result, fg=color)
        self.score_label.config(text=f"Score - You: {self.player_score}, Computer: {self.computer_score}, Ties: {self.tie_score}")

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()