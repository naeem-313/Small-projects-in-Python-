import random


def Divider(char, length):
    return print("=" * length)


computer_choice = ["rock", "paper", "scissor"]
Divider("*", 55)

print("WELOCME TO ROCK PAPER SCISSOR GAME")

Divider("*", 55)


while True:                                              # loop forever until user types quit
    user_guess = input(
        "\nEnter your guess (rock, paper, scissors) or 'quit': ").lower()

    if user_guess == "quit":                             # check quit at top — only ONE input line needed
        break

    computer_guess = random.choice(computer_choice)
    print(f"\nComputer Chose  {computer_guess}")
    if user_guess not in computer_choice:
        print("Wrond Input ! try again")
    elif computer_guess == user_guess:
        print("It's TIE")

    elif (
        (user_guess == "rock" and computer_guess == "scissors") or
        (user_guess == "scissors" and computer_guess == "paper") or
        (user_guess == "paper" and computer_guess == "rock")
    ):
        print("YOU WIN")
    else:
        print("YOU LOSE")

    Divider("-", 55)

print("THANKS FOR PLAYING GAME GOOD BYE")
