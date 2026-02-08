import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
friends[2] = "Cristal"
friends.append("Frizie")
friends.extend(["Grace", "Hail"])

print(random.choice(friends))