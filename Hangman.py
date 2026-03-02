import random

def hangman():

    print("\n--------- Welcome to Hangman Game ---------\n")

    words = [
        "apple","italy","pizza","banana","japan","sushi",
        "france","croissant","mango","australia","burger",
        "strawberry","brazil","pasta","laptop","smartphone",
        "tablet","smartwatch","headphones","camera",
        "television","router","speaker","monitor"
    ]

    fruits = ["apple","banana","mango","strawberry"]
    countries = ["italy","japan","france","australia","brazil"]
    food_items = ["pizza","sushi","croissant","burger","pasta"]
    electronic_devices = [
        "laptop","smartphone","tablet","smartwatch",
        "headphones","camera","television","router",
        "speaker","monitor"
    ]

    # Hangman stages
    stages = [
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
               |
               |
        --------
        """,
        """
           -----
           |   |
               |
               |
               |
        --------
        """
    ]

    word = random.choice(words)

    # Hint system
    if word in fruits:
        print("HINT: Fruit name 🍎")
    elif word in countries:
        print("HINT: Country name 🌍")
    elif word in food_items:
        print("HINT: Food item 🍕")
    else:
        print("HINT: Electronic device 💻")

    display = ["_"] * len(word)
    guessed_letters = []
    chances = 6
    score = 0

    print(" ".join(display))

    while chances >= 0:

        print(stages[chances])

        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
                    score += 10

            print("Correct Guess ✅")
        else:
            chances -= 1
            score -= 5
            print("Wrong Guess ❌")

        print("Word:", " ".join(display))
        print("Score:", score)

        if "_" not in display:
            print("\n🎉 YOU WON! 🎉")
            print("Final Score:", score)
            break

        if chances < 0:
            print("\n💀 YOU ARE HANGED 💀")
            print("Correct Word:", word)
            print("Final Score:", score)

    # Replay
    again = input("\nPlay again? (y/n): ")
    if again.lower() == "y":
        hangman()
    else:
        print("Thanks for playing 😊")


hangman()
