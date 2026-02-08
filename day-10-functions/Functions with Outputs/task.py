# def format_name(f_name, l_name):
#     formatted_f_name = f_name.title()
#     formatted_l_name = l_name.title()
#     return f"{formatted_l_name}, {formatted_f_name}"
#
# formatted_string = format_name(f_name = input("Was ist dein Vorname? "), l_name = input("Was ist dein Nachname? "))
# print(formatted_string)
#
# output = len("AnGerA")


def func_1(text):
    return text + text

def func_2(text):
    return text.title()

output = func_2(func_1("Halo!"))
print(output)