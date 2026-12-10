import time
import random

BANNER = """⣰⣾⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⣾⣿⣾⣾⣾⣿⣶⣶⣶⣶⣤⣦⣤⣦⣤⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶
⣸⣿⡀⠂⣸⡇⡀⠂⣸⡿⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡈⠋⡉⢻⣿⡋⣩⡏⡉⠋⡉⠋⡉⠋⡉⠋⡉⠋⡉⢻⣿⣿
⣸⣿⡄⠂⣾⡃⡀⠂⣼⡇⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⣲⣾⣷⣦⠂⡀⠂⡀⢺⣿⣶⣿⡇⡀⠂⡀⠂⣀⡂⡀⠂⡀⠂⣤⣺⣿⣿
⡸⣿⡆⠂⣿⠃⡀⠂⣿⠃⣀⣂⡀⣶⡆⠂⡀⣺⣿⠂⣀⣿⡃⠊⣿⡆⡀⠂⣠⣿⣿⢺⣿⡇⡀⣲⣦⢺⣿⡇⡀⠂⡀⢢⣿⢻⣿⣿
⡀⣿⡀⢲⣿⠂⡀⢺⡿⠂⣼⣿⡀⣿⡇⠂⡀⣿⡏⠂⣼⠃⡀⠂⡘⠃⡀⠂⣾⢻⡟⣾⣿⡇⣀⣿⣿⢺⡿⣧⡀⠂⡀⢺⡏⢺⣿⣿
⣸⣿⡀⢺⣧⣦⣤⣾⡇⢺⣿⣿⡀⣿⣿⣆⡀⣿⡇⢲⣿⠂⡀⠂⡀⠂⡀⢺⣿⢺⣧⣿⣾⡇⣼⣿⣿⢺⣇⢻⣆⠂⡀⢺⡇⢺⣿⡟
⣸⣿⡀⣾⡋⠋⡀⣿⡆⣺⣇⣿⣦⢻⡿⣿⡄⣿⡀⢺⣿⠂⡾⠛⣿⠛⡛⣻⡏⣿⣿⡏⣾⣧⣿⣟⣿⡾⣿⡂⣿⡆⡀⣺⡇⢺⣿⡇
⣼⣿⡀⣿⡀⠂⡀⣿⣇⣿⡿⠻⣷⠺⣿⠻⣧⣿⡀⠚⣿⣂⣀⣺⣿⠂⣀⣿⡀⣿⡿⠃⣾⣿⣿⠛⣻⡇⣿⡇⡈⢿⣄⣿⡀⢺⣿⡇
⣾⣿⡀⣿⡀⠂⡀⣿⣿⡿⡀⠂⣿⡆⣿⡂⣻⣿⡀⠂⡘⠻⡿⠟⡁⠂⣸⡏⡀⠊⡀⠂⣿⣿⡿⠂⡘⣿⣸⣧⡀⠊⣿⣿⡀⣺⣿⡇
⣺⣿⣀⣻⣀⣂⣀⣋⣈⣃⡀⠂⡘⠃⣈⣃⣀⣋⣀⣂⣀⣂⣀⣂⣀⣂⣛⣃⣀⣂⣀⣢⣤⣮⣤⣦⣤⣻⣿⣋⣀⣂⣈⣛⣠⣿⣿⠃
⣾⣿⣿⣿⡿⠿⡿⣿⣿⣿⣿⠿⡿⠿⡿⠻⡿⠿⡿⠿⡿⠿⡿⠿⡿⠿⡿⠿⡛⠛⡛⠛⡛⠛⡛⠛⡛⠛⡛⠻⡿⠿⡿⠿⣿⠇"""

WORDS = ["apple", "banana", "orange", "computer", "python", "keyboard", "mountain",
         "river", "ocean", "forest", "sunshine", "moon", "star", "cloud", "thunder",
         "happy", "creative", "adventure", "mystery", "freedom", "wonder", "beautiful",
         "curious", "journey", "dream", "code"]

MAX_GUESSES = 10

GOOD = ["🎯 Nailed it!", "🔥 You're on fire!", "😎 Too easy.", "✨ Ooh, shiny letter!",
        "🧠 Big brain move.", "👏 The crowd goes wild!", "🍀 Lucky guess... or skill?"]
BAD = ["💀 Ouch. That one hurt.", "😬 Yikes, nope.", "🪦 The rope gets tighter...",
       "🙈 Not even close.", "🐌 The hangman is getting closer...", "😱 Noooo!",
       "🤡 Swing and a miss!"]


def clear():
    print("\033c", end="")          # clears the screen


def greeting():
    print("Welcome To....")
    time.sleep(1)
    print("Leeland's HANGMAN")
    time.sleep(1)
    print(BANNER)


def draw(wrong):
    # Draws one more piece of the hangman for each wrong guess (10 pieces)
    def part(n, s):
        return s if wrong >= n else " " * len(s)
    print("  " + part(3, "+---+"))
    print("  " + part(4, "|") + "   " + part(2, "|"))
    print("  " + part(5, "O") + "   " + part(2, "|"))
    print(" " + part(7, "/") + part(6, "|") + part(8, "\\") + "  " + part(2, "|"))
    print(" " + part(9, "/") + " " + part(10, "\\") + "  " + part(2, "|"))
    print("      " + part(2, "|"))
    print(part(1, "========="))


def show(secret_word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in secret_word)


def mood(left):
    # The little guy gets more nervous as guesses run out
    if left >= 7:
        return "🙂 Feeling good."
    if left >= 4:
        return "😟 Getting a little nervous..."
    if left >= 2:
        return "😰 Sweating bullets!"
    return "🚨 LAST CHANCE! Choose wisely!"


def celebrate():
    for frame in ("   *    .   *   ", " .  🎆   *  🎇 . ", "🎉  YOU  WIN!  🎉"):
        clear()
        print(frame)
        time.sleep(0.4)


def get_guess(guessed):
    while True:
        guess = input("enter a letter: ")
        if len(guess) != 1:
            print("Needs to be 1 letter")
        elif not (guess.isalpha() and guess.islower()):
            print("Needs to be a lowercase letter")
        elif guess in guessed:
            print("You already guessed '" + guess + "'")
        else:
            return guess


def drumroll(secret_word):
    for i in range(3):
        for frame in ("  / _ ", "  _ \\ "):
            clear()
            print("The word was...")
            print(frame)
            time.sleep(0.5)
    print(secret_word + "!")
    time.sleep(1)
    print("Thanks for playing! 👋")


def play():
    secret_word = random.choice(WORDS)
    guessed = set()
    wrong = 0
    streak = 0
    greeting()
    print("\nI'm thinking of a word with " + str(len(secret_word)) + " letters. Save the stick figure! 🕴️")

    while wrong < MAX_GUESSES and not set(secret_word) <= guessed:
        left = MAX_GUESSES - wrong
        print("\n" + show(secret_word, guessed))
        print("❤️" * left + "  " + mood(left))
        letter = get_guess(guessed)
        guessed.add(letter)
        clear()
        if letter in secret_word:
            streak += 1
            hits = secret_word.count(letter)
            print("Good guess! " + random.choice(GOOD))
            if hits > 1:
                print("'" + letter + "' shows up " + str(hits) + " times! 💥")
            if streak >= 3:
                print("🔥 " + str(streak) + " in a row! Combo!")
        else:
            streak = 0
            print("No good. " + random.choice(BAD))
            wrong += 1
        draw(wrong)

    time.sleep(1)
    if wrong < MAX_GUESSES:
        celebrate()
        print("\n" + show(secret_word, guessed))
        spare = MAX_GUESSES - wrong
        print("You got it with " + str(spare) + (" guess" if spare == 1 else " guesses") + " to spare! 🏆 The stick figure lives!")
    else:
        print("Better luck next time... 🪦 The stick figure did not make it.")
        time.sleep(1)
        drumroll(secret_word)
        return
    time.sleep(1)
    print("Thanks for playing! 👋")


play()
