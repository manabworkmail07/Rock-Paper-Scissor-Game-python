# Rock paper scissor game
import random
import winsound
import tkinter as tk

# Score variables
wins = 0
losses = 0
ties = 0

# Sound function
def play_sound(result):
    if result == "win":
        winsound.Beep(1000, 300)
    elif result == "lose":
        winsound.Beep(400, 500)
    elif result == "tie":
        winsound.Beep(700, 300)

# Game logic
def play(user_choice):
    global wins, losses, ties

    computer = random.choice([-1, 0, 1])
    reverseDict = {1: "Rock", -1: "Paper", 0: "Scissor"}

    user_label.config(text=f"You: {reverseDict[user_choice]}")
    comp_label.config(text=f"Computer: {reverseDict[computer]}")

    if user_choice == computer:
        ties += 1
        result_label.config(text="It's a Tie!")
        play_sound("tie")

    elif (user_choice - computer == 1) or (user_choice - computer == -2):
        wins += 1
        result_label.config(text="You Win!")
        play_sound("win")

    else:
        losses += 1
        result_label.config(text="You Lose!")
        play_sound("lose")

    # Update scoreboard
    score_label.config(text=f"Wins: {wins}   Losses: {losses}   Ties: {ties}")

# Create window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("450x350")

# Title
title = tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 16))
title.pack(pady=10)

# Scoreboard label
score_label = tk.Label(root, text="Wins: 0   Losses: 0   Ties: 0", font=("Arial", 12))
score_label.pack()

# Labels
user_label = tk.Label(root, text="You: ", font=("Arial", 12))
user_label.pack()

comp_label = tk.Label(root, text="Computer: ", font=("Arial", 12))
comp_label.pack()

result_label = tk.Label(root, text="Result: ", font=("Arial", 14))
result_label.pack(pady=10)

# Buttons
frame = tk.Frame(root)
frame.pack(pady=20)

rock_btn = tk.Button(frame, text="Rock", width=10, command=lambda: play(1))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(frame, text="Paper", width=10, command=lambda: play(-1))
paper_btn.grid(row=0, column=1, padx=5)

scissor_btn = tk.Button(frame, text="Scissor", width=10, command=lambda: play(0))
scissor_btn.grid(row=0, column=2, padx=5)

# Run app
root.mainloop()