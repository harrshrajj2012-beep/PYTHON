import random

number = random.randint(1, 10)
guess = 0

print("I am thinking of a number between 1 and 10")

while guess != number:
    guess = int(input("Enter your guess: "))

    if guess > number:
        print("Too high!")
    elif guess < number:
        print("Too low!")
    else:
        print("Correct! 🎉 You guessed it")

