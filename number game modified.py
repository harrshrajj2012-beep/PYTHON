#                                   NUMBER GAME.PY

import random

number = random.randint(1,10)
guesses_left = 5

print("I am thinking of a number between 1-10")
print("you have 5 tries to guess it")

while guesses_left > 0:
    guess = int(input("enter guess: "))
    
    if guess > number:
        print("too high")
    elif guess < number:
        print("too low!")
    else:
        print("correct! 🎉 You guessed it")
        break

    guesses_left -= 1
    print("guesses left:",guesses_left)

if guesses_left == 0:
    print("game over the number was",number) 

