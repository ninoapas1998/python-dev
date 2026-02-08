# word_list = ["aardvark", "baboon", "camel"]

# TODO-1 - Randomly choose a word from the word_list and assign it to a variable called chosen_word. Then print it.

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.

# TODO-3 - Check if the letter the user guessed (guess) is one of the letters in the chosen_word. Print "Right" if it
#  is, "Wrong" if it's not.

import random
from hangman_words import word_list

lives = 6
chosen_word = random.choice(word_list)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"

print("Word to guess: " + placeholder)

game_over = False
correct_letter = []

while not game_over:
    guess = input("Guess a letter: ").lower()

    if guess in correct_letter:
        print(f"You've already guessed '{guess}'.")
    else:
        correct_letter.append(guess)

        display = ""
        for letter in chosen_word:
            if letter in correct_letter:
                display += letter
            else:
                display += "_"

    print(display)

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}. That's not in the word.")
        print("You have " + str(lives) + " lives left.")
        if lives <= 0:
            print(f"Game over! The chosen word was '{chosen_word}'.")
            break

    if "_" not in display:
        print("You won!")
        break