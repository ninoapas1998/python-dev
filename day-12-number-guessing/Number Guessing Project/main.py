import art
from random import randint
print(art.logo)

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5
turns = 0

def check_answer(user_guess, actual_number, turns):
    """Vergleicht die Antwort mit dem Tipp und gibt die Anzahl der verbleibenden Züge zurück."""
    if user_guess > actual_number:
        print("Zu hoch. Rate erneut!")  # Too high. Guess again!
        return turns -1
    elif user_guess < actual_number:
        print("Zu niedrig. Rate erneut!") # Too low. Guess again!
        return turns -1
    else:
        print(f"Du hast es! Die Antwort ist {actual_number}.") # You got it! The answer is {actual_number}.

def diff_level():
    choose = input("Wähle einen Schwierigkeitsgrad. Tippe „easy“ oder „hard“: ")  # Choose a difficulty. Type 'easy' and 'hard' mode:
    if choose == "easy":
        return EASY_LEVEL_TURNS

    elif choose == "hard":
        return HARD_LEVEL_TURNS

def game():
    print("Willkommen zum Zahlenratespiel!")  # Welcome to the Number Guessing Game!
    print("Ich denke an eine Zahl zwischen 1 und 100.")  # I'm thinking of a number between 1 and 100.
    answer = randint(1, 100)

    def hidden():
        print(f"{answer}") # hide this

    turns = diff_level()
    guess = 0
    while guess != answer:
        print(f"Du hast noch {turns} Versuche, um die Zahl zu erraten.")  # You have {turns} attempts remaining to guess the number.
        guess = int(input("Gib eine Schätzung ein: "))  # Make a guess:
        turns = check_answer(guess, answer, turns)
        if turns == 0:
            print("Du hast keine Versuche mehr übrig. Du hast verloren!") # You've ran out of guesses. You lose!
            return
        else:
            print("Rate noch einmal!") # Guess again!
game()