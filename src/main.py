import json
import random

VOCABULARY_FILE = "src/vocabulary.json"

def load_vocabulary():
    """Loads the vocabulary from the JSON file."""
    try:
        with open(VOCABULARY_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"english_to_spanish": {}}

def save_vocabulary(vocabulary):
    """Saves the vocabulary to the JSON file."""
    with open(VOCABULARY_FILE, "w") as f:
        json.dump(vocabulary, f, indent=2)

def add_word(vocabulary):
    """Adds a new word to the vocabulary."""
    english_word = input("Enter the English word: ")
    spanish_word = input("Enter the Spanish translation: ")
    vocabulary["english_to_spanish"][english_word] = spanish_word
    save_vocabulary(vocabulary)
    print(f"'{english_word}' has been added.")

def take_quiz(vocabulary):
    """Quizzes the user with a random word."""
    words = vocabulary["english_to_spanish"]
    if not words:
        print("No words in the vocabulary to quiz.")
        return

    english_word, spanish_word = random.choice(list(words.items()))

    guess = input(f"What is the Spanish translation of '{english_word}'? ")
    if guess.lower() == spanish_word.lower():
        print("Correct!")
    else:
        print(f"Wrong. The correct translation is '{spanish_word}'.")

if __name__ == "__main__":
    vocabulary = load_vocabulary()

    while True:
        print("\nMenu:")
        print("1. Add a new word")
        print("2. Take a quiz")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_word(vocabulary)
        elif choice == "2":
            take_quiz(vocabulary)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
