import random

def play():
    secret = random.randint(1, 100)
    guess = 0
    count = 0
    while guess != secret:
        guess = int(input("Guess a number from 1 to 100: "))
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
