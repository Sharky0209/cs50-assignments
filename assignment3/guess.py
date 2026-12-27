import random

# Pick a pseudorandom integer between 1 and 10, inclusive.
secret = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == secret:
    print("Correct! You guessed the number.")
else:
    print(f"Incorrect. The number was {secret}.")
