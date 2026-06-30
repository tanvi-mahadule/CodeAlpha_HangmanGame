import random

words = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard",
    "internet",
    "science",
    "algorithm"
]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("=" * 40)
print("      WELCOME TO HANGMAN GAME")
print("=" * 40)

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", word)
        break

    print(f"Remaining Attempts: {max_attempts - wrong_guesses}")

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")

else:
    print("\nGame Over!")
    print("The correct word was:", word)