import random


def outcome(user_guess, computer_guess):
    if user_guess == computer_guess:
        return "Draw!"
    elif user_guess.lower() == "rock":
        return (
            "🎊Congratulation, you win!!🎊"
            if computer_guess == "scissors"
            else "You lose!"
        )
    elif user_guess.lower() == "paper":
        return (
            "🎊Congratulation, you win!!🎊" if computer_guess == "rock" else "You lose!"
        )
    return "🎊Congratulation, you win!!🎊" if computer_guess == "paper" else "You lose!"


play = "y"
while play.lower().strip() == "y":
    options = ("rock", "paper", "scissors")
    user_guess = input("\nChoose rock, paper, or scissors: ").strip()
    computer_guess = random.choice(options)

    while user_guess.lower() not in options:
        print("Your guess must be one of the specified strings")
        user_guess = input("\nChoose rock, paper, or scissors: ").strip()
    else:
        print(f"""Computer: {computer_guess}
{outcome(user_guess, computer_guess)}
""")

    play = input("Do you want to continue playing? Y/N: ").strip()
    if play.lower() == "n":
        print(
            "Thank you for playing rock, paper, scissors with us 😊. See you next time."
        )
        break
    else:
        while play.lower() != "n" and play.lower() != "y":
            if play.lower() == "":
                print("Error 204: Blank input detected - type 'Y' or 'N'!\n")
            else:
                print(
                    "Error 412: Continue condition unclear. Please enter 'Y' to stay or 'N' to bounce\n"
                )
            play = input("Do you want to continue playing? Y/N: ").strip()
