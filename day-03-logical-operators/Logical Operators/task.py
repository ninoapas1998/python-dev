print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Child tickets are $5.")
    elif age <= 24 and age >= 13:
        bill = 7
        print("Youth tickets are $7.")
    elif age <= 44 and age >= 25:
        bill = 8
        print("Adult tickets are $8.")
    elif age <= 59 and age >= 45:
        bill = 6
        print("Pre senior citizens are $6.")
    else:
        bill = 5
        print("Senior citizen tickets are $5.")

    wants_photo = input("Do you want a photo taken? Y or N. ")
    if wants_photo == "Y":
        bill += 3

    print(f"Your final bill is ${bill}")

else:
    print("Sorry, you have to grow taller before you can ride.")
