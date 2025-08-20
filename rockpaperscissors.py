import random

ai_score = 0
player_score = 0

pairs = {
        "r":"s",
        "s":"p",
        "p":"r",
    }

emojis = {
    "r":"🪨",
    "s":"✂️",
    "p":"📄"
}

while True:
    ai_choice = random.choice(["r", "p", "s"])

    def PlayerChoice():
        choice = input("Rock, paper, or scissors? (r/p/s): ")

        while choice.lower() not in ["r", "p", "s"]:
            choice = input("Rock, paper, or scissors? (r/p/s): ")

        return choice.lower()

    def ComparisonChoice(choice):
        global ai_score
        global player_score
        if pairs[choice.lower()] == ai_choice:
            print(f"You chose {emojis[choice.lower()]}. AI chose {emojis[ai_choice]}. You win")
            player_score += 1
        elif pairs[ai_choice] == choice.lower():
            print(f"You chose {emojis[choice.lower()]}. AI chose {emojis[ai_choice]}. You lose")
            ai_score += 1
        else:
            print(print(f"You chose {emojis[choice.lower()]}. AI chose {emojis[ai_choice]}. Tie!"))

    choice = PlayerChoice()
    ComparisonChoice(choice)

    def Continue():
        cont = str(input("Do you want to play again? (y/n): "))
        while cont.lower() not in ["y", "n"]:
            print("Invaild choice.")
            cont = str(input("Do you want to play again? (y/n): "))

        if cont.lower() == "n":
            print(f"Player score: {player_score}")
            print(f"AI score: {ai_score}")
            if player_score > ai_score:
                print("You won!")
            else:
                print("You lost!")

            print("Thanks for playing")
            return False

        return True

    while not Continue():
        break
