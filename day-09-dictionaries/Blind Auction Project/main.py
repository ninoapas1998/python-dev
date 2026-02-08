# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

import art
print(art.logo)

print("Halo!")
# print("\n" * 100)

# input("何かを書いています: ")
# input("Tippe etwas: ")

def find_highest_bidder(bidding_dic):
    winner = ""
    highest_bid = 0
    max(bidding_dic)
    for bidder in bidding_dic:
        bid_amount = bidding_dic[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"Der Gewinner ist {winner} mit einem Gebot von {highest_bid}.")

bids = {}
continue_bidding = True
while continue_bidding:
    name = input("Wie heißen Sie? ")
    price = int(input("Wie hoch ist Ihr Gebot (in EUR)? "))
    bids[name] = price
    should_cont = input("Gibt es weitere Bieter? Geben Sie ‚Ja‘ oder ‚Nein‘ ein\n ").lower()
    if should_cont == "nein":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_cont == "ja":
        print("\n" * 20)



