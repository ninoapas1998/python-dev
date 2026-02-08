enemies = ["Skeleton", "Zombie", "Alien"]
game_lvl = 3

def create_enemy():
    new_enemy = ""
    if game_lvl < 5:
        new_enemy = enemies[0]

    print(new_enemy)
    
