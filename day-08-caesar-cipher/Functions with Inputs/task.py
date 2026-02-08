# def greet():
#     print("Halo!")
#     print("Wie geht es dir?")
#     print("Ist das Wetter schön?")
#
# greet()

# --------------------

# def greet_w_name(name):
#     print(f"Halo {name}!")
#     print(f"Wie geht es dir, {name}?")
#
# greet_w_name(input("Wie heißt du? "))

# --------------------

def greet_w(name, loc):
    print(f"Halo, {name}!")
    print(f"I'm from {loc}.")

greet_w("Max", "Nederlands")

# ------------------------------

def calculate_love_score(name1, name2):
    combined_names = (name1 + name2).lower()

    true_count = (
        combined_names.count("t") +
        combined_names.count("r") +
        combined_names.count("u") +
        combined_names.count("e")
    )

    love_count = (
        combined_names.count("l") +
        combined_names.count("o") +
        combined_names.count("v") +
        combined_names.count("e")
    )

    love_score = int(str(true_count) + str(love_count))
    print(love_score)

calculate_love_score("Kanye West", "Kim Kardashian")