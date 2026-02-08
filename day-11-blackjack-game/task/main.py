import art
import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    """Take a list of cards and return the score calculated from the cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards) == 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Unentschieden!"
    elif c_score == 0:
        return "Verloren, der Gegner hat Blackjack"
    elif u_score == 0:
        return "Du gewinnst mit einem Blackjack!"
    elif u_score > 21:
        return "Du hast dich überkauft. Du verlierst!"
    elif c_score > 21:
        return "Der Gegner hat sich überkauft. Du gewinnst!"
    elif u_score > c_score:
        return "Du gewinnst!"
    else:
        return "Du verlierst!"

def play_game():
    print(art.logo)
    user_cards = []
    computer_cards = []
    user_score = -1
    computer_score = -1
    is_game_over = False

    # Returns a random card from the deck
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Deine Karten: {user_cards}, aktueller Punktestand: {user_score}")
        print(f"Computer-Karten: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Tippe „y“, um eine weitere Karte zu bekommen, oder „n“, um zu passen: ")
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Deine endgültige Hand: {user_cards}. Endpunktzahl: {user_score}")
    print(f"Endgültige Hand des Computers: {computer_cards}. Endpunktzahl: {computer_score}")
    print(compare(user_score, computer_score))

while input("\nMöchtest du eine Runde Blackjack spielen? Tippe „y“ oder „n“: ") == "y": # Do you want to play a game of Blackjack? Type 'y' or 'n':
    print("\n" * 20)
    play_game()

# Current score:
# Computer's first card:
# Type 'y' to get another card, type 'n' to pass: