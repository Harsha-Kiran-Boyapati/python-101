import random

def ask_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("That was not a number")
        return None

def play():
    secret = random.randint(1, 100)
    guess = 0
    count = 0
    while guess != secret:
        guess = ask_number("Guess a number from 1 to 100: ")
        if guess is not None:
            count = count + 1
            if guess < secret:
                print("Higher")
            elif guess > secret:
                print("Lower")
    print(f"Correct! You took {count} guesses.")

again = "y"
while again == "y":
    play()
    again = input("Play again? (y/n) ")
