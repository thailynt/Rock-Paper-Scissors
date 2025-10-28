import random
print("=== Rock Paper Scissors Game ===")
# Get user choice
user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
# Game options 
options = ["rock", "paper", "scissors"]
# check if input is valid
if user_choice not in options:
    print("Invalid choice! Please choose rock, paper, or scissors.")
else:
    # computer makes random choice
    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")
    # Determine the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("Computer wins!") 