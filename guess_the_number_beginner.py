import random

number = random.randint(1, 50)
lives = 5

print('Guess the Number Game')
print("Im thinking of a number between 1 and 50.")

while lives > 0:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess == number:
        print("Correct! You guessed the number.")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")

    lives -= 1
    print(f"Lives left: {lives}")

if lives == 0:
    print(f"Game Over! The number was: {number}")