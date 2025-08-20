import random

attempts = 0
number = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))

        if guess == number:
            print(f"You guessed right in {attempts} attempts")
            break
        elif guess > number:
            print("Too high")
            attempts += 1
        elif guess < number:
            print("Too low")
            attempts += 1

    except ValueError:
        print("Sorry, I didn't understand that.")

