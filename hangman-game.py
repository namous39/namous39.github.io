import time
import random

def greeting():
    print("Welcome To....")
    time.sleep(1)
    print("꧁leeland's HANGMAN꧂")
    print(" ")
    time.sleep(1)
    print("⣰⣾⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⣾⣿⣾⣾⣾⣿⣶⣶⣶⣶⣤⣦⣤⣦⣤⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶")
    print("⣸⣿⡀⠂⣸⡇⡀⠂⣸⡿⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡈⠋⡉⢻⣿⡋⣩⡏⡉⠋⡉⠋⡉⠋⡉⠋⡉⠋⡉⢻⣿⣿")
    time.sleep(1)
    print("⣸⣿⡄⠂⣾⡃⡀⠂⣼⡇⡀⠂⡀⠂⡀⠂⡀⠂⡀⠂⡀⣲⣾⣷⣦⠂⡀⠂⡀⢺⣿⣶⣿⡇⡀⠂⡀⠂⣀⡂⡀⠂⡀⠂⣤⣺⣿⣿")
    print("⡸⣿⡆⠂⣿⠃⡀⠂⣿⠃⣀⣂⡀⣶⡆⠂⡀⣺⣿⠂⣀⣿⡃⠊⣿⡆⡀⠂⣠⣿⣿⢺⣿⡇⡀⣲⣦⢺⣿⡇⡀⠂⡀⢢⣿⢻⣿⣿")
    time.sleep(1)
    print("⡀⣿⡀⢲⣿⠂⡀⢺⡿⠂⣼⣿⡀⣿⡇⠂⡀⣿⡏⠂⣼⠃⡀⠂⡘⠃⡀⠂⣾⢻⡟⣾⣿⡇⣀⣿⣿⢺⡿⣧⡀⠂⡀⢺⡏⢺⣿⣿")
    print("⣸⣿⡀⢺⣧⣦⣤⣾⡇⢺⣿⣿⡀⣿⣿⣆⡀⣿⡇⢲⣿⠂⡀⠂⡀⠂⡀⢺⣿⢺⣧⣿⣾⡇⣼⣿⣿⢺⣇⢻⣆⠂⡀⢺⡇⢺⣿⡟")
    time.sleep(1)
    print("⣸⣿⡀⣾⡋⠋⡀⣿⡆⣺⣇⣿⣦⢻⡿⣿⡄⣿⡀⢺⣿⠂⡾⠛⣿⠛⡛⣻⡏⣿⣿⡏⣾⣧⣿⣟⣿⡾⣿⡂⣿⡆⡀⣺⡇⢺⣿⡇")
    print("⣼⣿⡀⣿⡀⠂⡀⣿⣇⣿⡿⠻⣷⠺⣿⠻⣧⣿⡀⠚⣿⣂⣀⣺⣿⠂⣀⣿⡀⣿⡿⠃⣾⣿⣿⠛⣻⡇⣿⡇⡈⢿⣄⣿⡀⢺⣿⡇")
    time.sleep(1)
    print("⣾⣿⡀⣿⡀⠂⡀⣿⣿⡿⡀⠂⣿⡆⣿⡂⣻⣿⡀⠂⡘⠻⡿⠟⡁⠂⣸⡏⡀⠊⡀⠂⣿⣿⡿⠂⡘⣿⣸⣧⡀⠊⣿⣿⡀⣺⣿⡇")
    print("⣺⣿⣀⣻⣀⣂⣀⣋⣈⣃⡀⠂⡘⠃⣈⣃⣀⣋⣀⣂⣀⣂⣀⣂⣀⣂⣛⣃⣀⣂⣀⣢⣤⣮⣤⣦⣤⣻⣿⣋⣀⣂⣈⣛⣠⣿⣿⠃")
    print("⣾⣿⣿⣿⡿⠿⡿⣿⣿⣿⣿⠿⡿⠿⡿⠻⡿⠿⡿⠿⡿⠿⡿⠿⡿⠿⡿⠿⡛⠛⡛⠛⡛⠛⡛⠛⡛⠛⡛⠻⡿⠿⡿⠿⣿⠇")
    time.sleep(1)
    
def drumroll():
    for i in range(5):
        print("The word was...")
        print(r"  / _ ")
        time.sleep(1)
        print('\033c')
        print("The word was...")
        print(r"  _ \ ")
        time.sleep(1)
        print('\033c')
    print(secret_word + "!")
    time.sleep(1)
    print("Thanks for playing!")

words = [
     "map", "moon", "star", "code", "crab", "seal", "plum", "harp", "echo", "onion",
    "fox", "apple", "panda", "cello", "armor", "banana", "pepper", "ocean", "cloud", "dream",
    "tiger", "polar", "mango", "peach", "piano", "flute", "drums", "tempo", "comet", "orbit",
    "pearl", "tomato", "potato", "cosmos", "museum", "wolf", "ruby", "wand", "myth", "turtle",
    "rabbit", "carrot", "meteor", "desert", "lagoon", "copper", "palace", "camera", "potion", "riddle",
    "secret", "legend", "create", "river", "happy", "koala", "ninja", "papaya", "kiwi", "orange",
    "forest", "garlic", "guitar", "planet", "nebula", "island", "tundra", "golden", "marble", "castle",
    "bridge", "garden", "pencil", "mosaic", "dragon", "pirate", "shield", "mirage", "enigma", "cheetah",
    "raccoon", "coconut", "cabbage", "lettuce", "prairie", "theater", "tractor", "griffin", "succeed", "circuit",
    "zebra", "shark", "whale", "topaz", "crown", "server", "freedom", "curious", "giraffe", "penguin",
    "octopus", "trumpet", "concert", "eclipse", "tornado", "diamond", "emerald", "scooter", "compass", "lantern",
    "origami", "unicorn", "samurai", "dungeon", "scepter", "inspire", "imagine", "persist", "monitor", "printer",
    "scanner", "charger", "caramel", "hedgehog", "internet", "coyote", "cherry", "violin", "rhythm", "canyon",
    "canvas", "invent", "memory", "savanna", "thunder", "dolphin", "leopard", "ostrich", "lobster", "hamster",
    "apricot", "spinach", "tsunami", "glacier", "granite", "stadium", "courage", "triumph", "sunshine", "tortoise",
    "seahorse", "broccoli", "cucumber", "mushroom", "electric", "titanium", "fortress", "monument", "carriage", "passport",
    "treasure", "illusion", "database", "cinnamon", "python", "wonder", "walrus", "melody", "rocket", "jungle",
    "silver", "bronze", "sketch", "knight", "shadow", "wisdom", "avocado", "believe", "vanilla", "mountain",
    "elephant", "starfish", "eggplant", "acoustic", "sapphire", "obsidian", "fountain", "airplane", "sailboat", "umbrella",
    "suitcase", "patience", "function", "pineapple", "satellite", "processor", "peacock", "pumpkin", "horizon", "volcano",
    "library", "gallery", "bicycle", "pottery", "explore", "achieve", "speaker", "battery", "browser", "galaxy",
    "valley", "viking", "computer", "flamingo", "clarinet", "asteroid", "platinum", "crocodile", "alligator", "telescope",
    "astronaut", "spaceship", "sandstone", "headphone", "chocolate", "harmony", "crystal", "pyramid", "balcony", "phoenix",
    "whisper", "justice", "honesty", "kangaroo", "zucchini", "windmill", "notebook", "kindness", "hardware", "quartz",
    "wizard", "beautiful", "chameleon", "orchestra", "hurricane", "peninsula", "limestone", "cathedral", "sculpture", "peppermint",
    "creative", "squirrel", "universe", "amethyst", "pavilion", "tapestry", "serenity", "variable", "blueberry", "mystery",
    "backpack", "submarine", "algorithm", "flashlight", "discover", "software", "raspberry", "avalanche", "waterfall", "spellbook",
    "journey", "gravity", "victory", "network", "microphone", "atmosphere", "lighthouse", "helicopter", "adventure", "butterfly",
    "saxophone", "courtyard", "symphony", "blizzard", "grizzly", "binoculars", "paintbrush", "supernova", "labyrinth", "motorcycle",
    "locomotive", "keyboard", "archipelago", "watermelon", "jellyfish", "constellation", "strawberry", "blackberry", "earthquake", "skyscraper"

]

greeting()
dif = input("Easy Medium or Hard? enter the first letter of the word: ").strip().lower()

if dif == "e":
    print("You've selected Easy mode")
    randomnumb = random.randint(0,99)
elif dif == "m":
    print("You've selected Medium mode")
    randomnumb = random.randint(100,199)
elif dif == "h":
    print("You've selected Hard mode")
    randomnumb = random.randint(200,299)
else:
    print("You've selected easy mode")
    randomnumb = random.randint(0,99)
    
secret_word = words[randomnumb]

guesses = 10
blanklist = []

for letter in secret_word:
  blanklist.append("𒄆")

blankword = "".join(blanklist)


def get_guess():
  while True:
    guess = input("enter a letter: ")
    if guess.islower():
      if len(guess) == 1:
        return guess
      else:
        print("Needs to be 1 letter")
    else:
      print("Needs to be lowercase")


while guesses > 0:
    
    print(blankword)
    current_letter = get_guess()
    print('\033c')

    if current_letter in secret_word:
        print("Good guess")
        for index in range(len(secret_word)):
            if secret_word[index] == current_letter:
                blanklist[index] = current_letter
                blankword = "".join(blanklist)
    else:
        print("No good")
        guesses = guesses - 1
        
        
    if guesses == 9:
        print(r" ( ) ")
    if guesses == 8:
        print(r" ( ) ")
        print(r"  |  ")
    if guesses == 7:
        print(r" ( ) ")
        print(r"  |\ ")
    if guesses == 6:
        print(r" ( ) ")
        print(r" /|\ ")
    if guesses == 5:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"  | ")
    if guesses == 4:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"/ |  ")
    if guesses == 3:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"/ | \ ")
    if guesses == 2:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"/ | \ ")
        print(r" / \ ")
    if guesses == 1:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"/ | \ ")
        print(r" / \ ")
        print(r"/     ")
    if guesses == 0:
        print(r" ( ) ")
        print(r" /|\ ")
        print(r"/ | \ ")
        print(r" / \ ")
        print(r"/   \  ")     
        
        
    if blankword == secret_word:
        print('\033c')
        print("You got it")
        time.sleep(1)
        break
        
        
if blankword != secret_word:
    print("Better luck next time")
    drumroll()
if blankword == secret_word:
    drumroll()
