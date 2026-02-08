from tkinter import *

LABEL_FONT_USE = ("Calibri", 16, "bold")
BUTTON_FONT_USE = ("Calibri", 14, "bold")

def button_clicked():
    new_text = input.get()
    button.config(text=new_text)

def miles_km():
    miles = float(miles_input.get())
    km = round(miles * 1.609, 2)
    kilometer_result.config(text=f"{km}")

window = Tk()
window.title("Mile to Kilometer Converter")
window.config(padx=20, pady=20)

miles_input = Entry(width=7)
miles_input.grid(column=1, row=0)

miles_label = Label(text="Mile/s")
miles_label.grid(column=2, row=0)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0, row=1)

kilometer_result = Label(text="0")
kilometer_result.grid(column=1, row=1)

kilometer_label = Label(text="km")
kilometer_label.grid(column=2, row=1)

button = Button(text="Convert", command=miles_km)
button.grid(column=1, row=2)





window.mainloop()



























# from tkinter import *
#
# FONT_USE = ("Montserrat", 14, "bold")
#
# window = Tk()
# window.title("My First Window")
# window.minsize(500, 300)
# window.config(padx=20, pady=20)
#
# my_label = Label()
# my_label.config(text="My Label", font=FONT_USE)
# my_label.pack()
#
# def button_clicked():
#     new_text = input.get()
#     my_label.config(text=new_text)
#
# button = Button(text="Click Me", command=button_clicked)
# button.pack(side="top")
# button.config(padx=20, pady=20)
#
#
# input = Entry(width=10)
# input.pack()
# print(input.get())
#
#
#
#
#
#
#
# window.mainloop()