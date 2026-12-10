import random

secret_words = ["peculiar", "cacophony", "rebuttal", "betrayal", "misanthropy", "detest", "linger", "starvation",
                "paranoid", "pleasant", "eerie", "anxious", "belittle", "fantasy", "illusion", "mirage", "catastrophe",
                "hospitable", "lurk", "refute", "dire", "cryptic", "benevolent", "transform", "morbid", "perplexing",
                "paradox", "moral", "humanity", "peak", "terrified", "submerged", "endure", "vast", "diabolical",
                "vivid", "plain", "aspiring", "secret", "ironic", "resistant", "indulge", "engulf", "organize",
                "organism", "rhetoric", "clinical", "somber", "pitiful", "absolute", "manifest", "parasite", "dispose",
                "ombre", "predict", "silhouette", "molecule", "atom", "erratic", "sulk", "myth", "formula", "inherent",
                "loop", "revolt", "excite", "heroic", "abstract", "mechanic"]
secret_word = random.choice(secret_words)

treasure_items = ["Diamonds", "Golden coins", "Dinosaur fossil", "Pirate gear", "Scuba gear", "Fishermen gear",
                  "Harpoon", "Shark teeth", "Pearls", "Scrapped metal", "Knights armor", "Weapons", "Spear", "Ruby",
                  "Emerald", "Dagger", "Magical orb"]
treasure = random.choice(treasure_items)

print("Story: \nYou come across an ancient door… \nA nervous, fidgeting eye lures you in, looking around, and welcoming you. \n'Hello,' it greets, 'Why are you here human?' it asks, blinking. You freeze, not knowing how to respond.\n…\nEventually, it continues, 'Do you seek my treasure? If so, you must guess my word.\nOne individual letter at a time–ten trials–one random word. \nYou decide; Why not?--and go ahead, guessing the word…")

number_of_tries = 10


def show_word(guessed):
    # Shows every guessed letter in its place and a dash for the rest
    shown = ""
    for ch in secret_word:
        if ch in guessed:
            shown = shown + ch
        else:
            shown = shown + "-"
    return shown


def get_guess():
    global number_of_tries
    guessed = []                      # every letter the player has tried
    print("\n" + show_word(guessed) + "  (" + str(len(secret_word)) + " letters)")

    while number_of_tries > 0:
        letter = input("\nPlease enter a letter: ")

        if len(letter) != 1:
            print("\nPlease enter ONLY ONE letter.")
            continue
        if not letter.isalpha() or not letter.islower():
            print("\nIt must be a lower-case letter!")
            continue
        if letter in guessed:
            print("\nYou already tried '" + letter + "'. Pick another one.")
            continue

        guessed.append(letter)
        if letter in secret_word:
            print("\nThat letter DOES exist in the secret word!")
        else:
            print("\nThat letter DOESN'T exist in the secret word.")
            number_of_tries -= 1

        print(show_word(guessed))
        print("Trials left: " + str(number_of_tries))

        if "-" not in show_word(guessed):
            print("\nCongrats! You have guessed the secret word, " + secret_word + ", correctly. \nThe living eye is astonished and thrilled, 'You actually guessed the secret word, " + secret_word + "!'\nA grand, ancient, treasure appears before you.\nYou kneel down to open it. What you find inside the chest is... " + treasure + "!")
            return

    print("\nYou have no more available trials left! The game has ended...YOU'VE FAILED--the treasure isn't yours...\nThe eye announces the secret word, '" + secret_word + "'.\nSoon, the door starts to fade, vanishing with the talking eye alongside it.")


get_guess()
