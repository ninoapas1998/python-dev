# TODO-1: Import and print the logo from art.py when the program starts.

import art
print(art.logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# TODO-2: What happens if the user enters a number/symbol/space?


def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1

    for letter in original_text:
        if letter not in alphabet:
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")


# TODO-3: Can you figure out a way to restart the cipher program?

should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    if direction == "encode" or direction == "decode":
        while True:
            text = input("Type your message:\n").lower()

            if all(char in alphabet for char in text):
                break
            else:
                print("Invalid input. Please try again.")

        while True:
            shift = input("Type the shift number:\n")

            if shift.isdigit():
                shift = int(shift)
                shift = shift % len(alphabet)  # handles numbers outside range
                break
            else:
                print("Invalid input. Please try again.")

        caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)

        restart = input("Type 'yes' to continue. Otherwise type 'no'.\n").lower()
        if restart == "no":
            should_continue = False
            print("Thank you for playing!")
    else:
        print("You have inputted the wrong command!")
        should_continue = True