print(r'''
*******************************************************************************
                                          _.-.._         _._
                                     _,/^^,y./  ^^^^"""^^\= \
                                     \y###XX;/  /     \    ^\^\
                                       `\Y^   /   .-==||==-.)^^
                   ,.-=""""=-.__       /^ (  (   -/<0>++<0>(
                 .^      .: . . :^===(^ \ (  (  /```^^^^^^^)
                /      .: .,GGGGp,_ .(   \   /    /-(o'~'o))
              .^      : . gGG"""YGG}. \   )   / /  _/-====-\
             /       (. .gGP  __ ~~ . .\  \  (    (  _.---._)
            /        (. (GGb,,)GGp. . . \_-^-.__(_ /______./
           (          \ . `"!GGP^ . . . . ^=-._--_--^^^^^~)
           (        /^^^\_. . . . . . . . . . . . . . . . )
           )       /     /._. . . . . . . . . . . . . ._.=)
           \      /      |  ^"=.. . . . . . . ._++""\"^    \
            \    |       |       )^|^^~'---'~^^      \     )
            )   /        )      /   \                 \    \
            |`  |        \     /\    \                (    /
            |   |         (   (  \ . .\               |   (
            )   |         )   )   ^^^^^^              |   |
           /. . \         |  '|                       )   (
           ^^^^^^         )    \                      /. . \
                          / . . \                     ^^^^^^
                          ^^^^^^^
*******************************************************************************
''')
print("Welcome to Treasure Island.")

print("Your mission is to find the treasure.\n")
choice = input("Where do you want to go? Left or Right? ").lower()
if choice == "left":
    choice1 = input("Swim or Wait? ").lower()
    if choice1 == "swim":
        choice2 = input("Which door? ").lower()
        if choice2 == "red":
            print("Burned by fire. Game Over!")
        elif choice2 == "yellow":
            print("You Win!")
        elif choice2 == "blue":
            print("Eaten by beasts. Game Over!")
        else:
            print("Game Over!")
    elif choice1 == "wait":
        print("Attacked by trout. Game Over.")
    else:
        print("Game Over!")
elif choice == "right":
    print("Fall into a hole. Game Over.")
else:
    print("Game Over!")
    print('You\'re a loser. Please press "Q" to quit.".')
