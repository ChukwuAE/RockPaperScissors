import random

# List of valid choices
choices = ["rock", "paper", "scissors"]

# Score tracking
user_score = 0
computer_score = 0
tie_score = 0

print("Welcome to Rock, Paper, Scissors!")

while True:
    # Get user input
    user_choice = input("\nChoose rock, paper, or scissors (or type 'quit' to exit): ").lower()

    # Exit condition
    if user_choice == "quit":
        break

    # Validate input
    if user_choice not in choices:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        continue

    # Get computer's random choice
    computer_choice = random.choice(choices)

    # Show choices
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Determine result
    if user_choice == computer_choice:
        print("It's a tie!")
        tie_score += 1
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Show current score
    print(f"\nScore => You: {user_score} | Computer: {computer_score} | Ties: {tie_score}")

# Final score summary
print("\nThanks for playing!")
print(f"Final Score => You: {user_score} | Computer: {computer_score} | Ties: {tie_score}")
