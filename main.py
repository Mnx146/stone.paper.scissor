import random

# Random choice for computer
computer = random.choice([1, -1, 0])

# User input
youstr = input("Enter your choice (rock/paper/scissor): ").lower()

# Dictionaries
youDict = {"rock": 1, "paper": -1, "scissor": 0}
reverseDict = {1: "rock", -1: "paper", 0: "scissor"}

# Check valid input first
if youstr not in youDict:
    print("Invalid input! Please choose rock, paper, or scissor.")
else:
    you = youDict[youstr]

    print(f"You chose {reverseDict[you]}")
    print(f"Computer chose {reverseDict[computer]}")

    # Game logic
    if you == computer:
        print("Tie, let's play again!")

    elif (
        (you == 1 and computer == 0) or
        (you == -1 and computer == 1) or
        (you == 0 and computer == -1)
    ):
        print("You win!")

    else:
        print("You lose!")