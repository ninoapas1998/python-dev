enemies = 1

my_global_var = 3

def my_function():
    print(my_global_var)

def my_function():
    my_local_var = 2
    print(my_local_var)

def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")


increase_enemies()
print(f"enemies outside function: {enemies}")

player_hp = 10
def game():
    def drink_potion():
        potion_str = 2
        print(player_hp)
    drink_potion()

print(player_hp)