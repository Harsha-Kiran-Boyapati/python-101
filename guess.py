import random

secret = random.randint(1, 100)
guess = 0

while guess != secret:
    guess = int(input("Guess a number from 1 to 100: "))
    if guess < secret:
        print("Higher")
    elif guess > secret:
        print("Lower")

print("Correct!")
