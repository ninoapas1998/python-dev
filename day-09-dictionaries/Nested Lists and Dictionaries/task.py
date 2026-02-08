japanese_w = {
    "Nansai desu ka.": "How old are you?",
    "Wakaranai": "I don't understand",
}

# asia_countries = {
#     "China": ["Beijing", "Chongqing", "Shanghai"],
#     "Philippines": ["Manila", "Cebu", "Davao"],
#     "Indonesia": ["Jakarta", "Bali"],
#     "Taiwan": ["Taipei", "Kaoshiung", "Taichung"],
# }
#
# print(asia_countries["Philippines"][1])

# ------------------

# nested_list = ["A", "B", "C", ["D", "E", "F"]]
# print(nested_list[3][2])

# ------------------

asia_travlog = {
    "China": {
        "num_prefecture_visited": 4,
        "cities_visited": ["Beijing", "Shanghai", "Chongqing", "Shenzhen"],
    },
    "Philippines": {
        "num_cities_visited": 4,
        "cities_visited": ["Manila", "Cebu", "Davao", "Baguio"],
    },
    "Taiwan": {
        "num_prefecture_visited": 4,
        "cities_visited": ["Taipei", "Kaoshiung", "Taichung"],
    },
}


print(asia_travlog["Philippines"]["num_cities_visited"])