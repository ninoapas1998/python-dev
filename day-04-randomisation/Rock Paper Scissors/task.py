import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

bato_bato_pick = [rock, paper, scissors]

print("******************************\n")
print("Type 0 for Rock")
print("Type 1 for Paper")
print("Type 2 for Scissors\n")
print("******************************\n")

human = int(input("Pick a number? "))
computer = random.randint(0, 2)

if human == 0 and computer == 0:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("It's atay!")

elif human == 0 and computer == 1:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You lose!")

elif human == 0 and computer == 2:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You won!")

elif human == 1 and computer == 0:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You won!")

elif human == 1 and computer == 1:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("It's atay!")

elif human == 1 and computer == 2:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You lose!")

elif human == 2 and computer == 0:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You lose!")

elif human == 2 and computer == 1:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("You won!")

elif human == 2 and computer == 2:
    print("\n******************************\n")
    print("You choose:")
    print(bato_bato_pick[human])
    print(f"Computer choose: \n{bato_bato_pick[computer]}")
    print("It's atay!")

else:
    print("Wrong Input!")