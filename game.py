import random

print("🎮 Rock, Paper, Scissors Game 🎮")

options = ["rock", "paper", "scissors"]
user_score = 0
comp_score = 0

while True:
    print("\nOptions: rock, paper, scissors, or quit")
    user = input("👉 Your choice: ").lower()

    if user == "quit":
        print(f"\nFinal Score - You: {user_score} | Computer: {comp_score}")
        print("👋 Thanks for playing!")
        break

    if user not in options:
        print("⚠️ Invalid choice. Try again.")
        continue

    comp = random.choice(options)
    print(f"💻 Computer chose: {comp}")

    if user == comp:
        print("😐 It's a tie!")
    elif (user == "rock" and comp == "scissors") or \
         (user == "paper" and comp == "rock") or \
         (user == "scissors" and comp == "paper"):
        print("🎉 You win this round!")
        user_score += 1
    else:
        print("💀 Computer wins this round!")
        comp_score += 1
