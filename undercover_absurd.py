import random


def get_random_word(words: list):
    return random.choice(words)


names = ["Ivaka", "Kosama", "Gushtera", "Jaro", "Kukata", "Tisho Bliznaka"]
places = ["Sofia", "St. Vlas", "Burgas", "Slunchaka", "Lulin", "Borovets"]
verbs = ["wrecks", "steals", "smuggles", "hides", "chases", "blows up", "launders"]
nouns = ["a suitcase full of counterfeit money", "the last warm banitsa",
         "a suspicious duffel bag", "a rusty BMW", "the secret police file"]
adverbs = ["dangerously", "secretly", "aggressively", "nervously", "elegantly", "accidentally", "with a smirk"]
details = ["because of a bad deal", "at midnight", "to impress the boss",
           "instead of eating lunch", "for no apparent reason", "during a police chase"]

print("This is the first random sentence:")
while True:
    random_sentence = []
    who_from_where = f"{get_random_word(names)} from {get_random_word(places)}"
    action = f"{get_random_word(adverbs)} {get_random_word(verbs)} {get_random_word(nouns)}"
    detail = get_random_word(details)

    random_sentence.append(who_from_where)
    random_sentence.append(action)
    random_sentence.append(detail)

    print(" ".join(random_sentence))
    input("Click [Enter] to generate a new one.")

