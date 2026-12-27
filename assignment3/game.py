import random

# Pick a pseudorandom integer between 1 and 25, inclusive.
secret = random.randint(1, 25)

for _ in range(5):
    guess = int(input("Guess a number between 1 and 25: "))
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("Correct! You guessed the number.")
        break
else:
    print(f"Sorry, you ran out of guesses. The number was {secret}.")
