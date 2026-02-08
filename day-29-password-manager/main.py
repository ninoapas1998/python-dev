from tkinter import *
from tkinter import messagebox
from random import randint, shuffle, choice
import pyperclip

# RANDOM PASSWORD
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)

# PASSWORD
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror(title="Error", message="Please fill all fields")

    is_okay = messagebox.askokcancel(title="Success", message=f"These are the infos you entered: \n{website} \n{email} \n{password} \nIs it okay to save?")

    if is_okay:
        with open('password.txt', 'a') as data_file:
            data_file.write("*** ENTRY ***\n")
            data_file.write(f"Website: {website}\n")
            data_file.write(f"Email: {email}\n")
            data_file.write(f"Password: {password}\n")
            data_file.write("*************\n")
            data_file.write("\n")
            website_entry.delete(0, END)
            password_entry.delete(0, END)

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
window.columnconfigure(1, weight=1)

canvas = Canvas(window, width=200, height=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website:")
website_label.grid(row=1, column=0, sticky=E, padx=5)

email_label = Label(text="Email:")
email_label.grid(row=2, column=0, sticky=E, padx=5)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0, sticky=E, padx=5)

website_entry = Entry(width=42)
website_entry.grid(row=1, column=1, columnspan=2, sticky=W+E, pady=2)
website_entry.focus()

email_entry = Entry(width=42)
email_entry.grid(row=2, column=1, columnspan=2, sticky=W+E, pady=2)
email_entry.insert(0, "vincent@github.com")

password_entry = Entry(width=23)
password_entry.grid(row=3, column=1, sticky=W+E, pady=2)

button_pass = Button(text="Generate Password", command=generate_password)
button_pass.grid(row=3, column=2, sticky=W, padx=5)
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2, sticky=W+E, pady=10)

window.mainloop()