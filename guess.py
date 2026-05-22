

import random

secret_number = random.randint(1, 100)

attempts = 0

print("===== NUMBER GUESSING GAME =====")
print("I am thinking of a number between 1 and 100.")

while True:


    guess = int(input("Enter your guess: "))

    attempts += 1


    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("\nCongratulations!")
        print("You guessed the correct number.")
        print("Number was:", secret_number)
        print("Total attempts:", attempts)
        break