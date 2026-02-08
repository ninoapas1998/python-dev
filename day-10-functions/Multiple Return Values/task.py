def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "Dein Name ist leer."
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"Result: {formated_f_name} {formated_l_name}"
    print("This got printed!")


print(format_name(f_name = input("Was ist dein Vorname? "), l_name = input("Was ist dein Nachname? ")))
