import random

MAX_ATTEMPTS = 7


def play_game():
    secret = random.randint(1, 100)   # computer picks a number
    print("\nI have picked a number between 1 and 100.")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    attempt = 1

    while attempt <= MAX_ATTEMPTS:
        try:
            guess = int(input(f"Attempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue   # ask again, attempt not counted

        if guess < 1 or guess > 100:
            print("Number must be between 1 and 100.")
            continue

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You win in {attempt} attempts!")
            break

        attempt += 1
    else:
        print(f"Game over! The number was {secret}.")


print("Welcome to the Number Guessing Game!")

while True:
    play_game()
    again = input("Play again? (yes/no): ").strip().lower()
    if again not in ("yes", "y"):
        print("Thanks for playing!")
        break