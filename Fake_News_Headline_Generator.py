import random


subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Eknath Shinde",
    "Tony Stark",
    "Nirmala Sitharaman",
    "Elvish Yadav",
    "Salman Khan",
]

actions = [
    "launches",
    "celebrates with",
    "cancels",
    "declares war on",
    "orders",
    "dances with",
    "eats"
]
places_or_things = [
    "Ganga Ghat",
    "Effiel Tower ",
    "Vada Pav",
    "found in a Mumbai Local Train",
    "inside parliament",
    "in pakistan",
    "during IPL Match",
    "with Taylor Swift",
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n",headline)

    user_input = input("\n Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break
    
print("\nThanks for using the Fake News Headline Generator. Have a Good Day!")
