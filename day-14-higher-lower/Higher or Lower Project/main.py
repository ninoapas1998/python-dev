import art
from game_data import data
import random

def format_data(account):
    account_name = account["name"]
    account_desc = account["description"]
    account_country = account["country"]
    return f"{account_name}, {account_desc} from {account_country}."

def check_answer(user_guess, a_followers, b_followers):
    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"

print(art.logo)

score = 0
should_cont = True
account_b = random.choice(data)

while should_cont:
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}")
    print(art.vs)
    print(f"Against B: {format_data(account_b)}")

    guess = input("Who has more followers? 'A' or 'B'? ").lower()

    print("\n" * 20)
    print(art.logo)

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    if is_correct:
        score += 1
        print(f"You're right! Current Score: {score}")
    else:
        print(f"Sorry, that's wrong. Final Score: {score}")
        should_cont = False

# You're right! Current score is { score }.
# Sorry! That's wrong! Your score is { score }.