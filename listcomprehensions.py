import random

def RollDice(choice):
    random_num = [1,2,3,4,5,6]

    while choice.lower() not in ["y","n"]:
        print("Invalid choice")
        choice = input("Please enter your choice (y/n): ")

    if choice.lower() == "y":
        print(f"({random.choice(random_num)}, {random.choice(random_num)})")
    elif choice.lower() == "n":
        print("Thanks for playing")
        return False

    return True

choice = input("Please enter your choice (y/n): ")
end = RollDice(choice)
while end:
    choice = input("Please enter your choice (y/n): ")
    end = RollDice(choice)
