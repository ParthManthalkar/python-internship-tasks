# Task 3: Guess the number game using a while loop and the random module
import random

secret = random.randint(1, 100)    # computer picks a hidden number
tries = 0                          # counts valid guesses
guessed = False

print("I am thinking of a number between 1 and 100.")

while not guessed:                 # repeat until the player is correct
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue                   # invalid input is not counted as a try

    if guess < 1 or guess > 100:
        print("Out of range! Guess between 1 and 100.")
        continue

    tries += 1                     # a valid guess is one try

    if guess > secret:
        print("Too high! Try a lower number.")
    elif guess < secret:
        print("Too low! Try a higher number.")
    else:
        guessed = True             # makes the while condition False

print(f"Correct! The number was {secret}. You took {tries} tries.")
