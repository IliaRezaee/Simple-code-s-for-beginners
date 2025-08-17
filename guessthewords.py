import random

words = ['python' , 'apple' , 'computer' , 'game' , 'mouse' , 'you']
word = random.choice(words)
guesses = set()
lives = 5

print("Guess the Word Game")
print(f"The word has {len(word)} letters.")

while lives > 0:
    display = "".join([letter if letter in guesses else "_" for letter in word])
    print("Word:", display)

    if "_" not in display:
        print("Congratulations! You guessed the word.")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guesses:
        print("You already guessed that letter.")
        continue

    guesses.add(guess)

    if guess not in word:
        lives -= 1
        print(f"Wrong! Lives left: {lives}")

if lives == 0:
    print(f"Game Over! The word was: {word}")