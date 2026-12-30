import random  # Import random module to choose a random word

def word_game():
    play_again = True  # Controls whether the game restarts

    # Main loop to allow replaying the game
    while play_again:
        print("-----------------------------------")
        print("WORD GUESSING GAME")
        print("-----------------------------------")
        print("The program selects a random word.")
        print("You must guess the word by entering one letter at a time.")
        print("You have a limited number of attempts.\n")

        # List of possible words
        words = ["apple", "banana", "computer", "python", "school"]

        # Randomly select a word from the list
        word = random.choice(words)

        guessed_letters = []  # Stores letters guessed by the user
        attempts = 6          # Number of incorrect guesses allowed
        guessed_word = False  # Tracks if the word is fully guessed

        # Loop runs while attempts remain and the word is not guessed
        while attempts > 0 and not guessed_word:
            display_word = ""  # Word display with guessed letters and underscores

            # Build the displayed word
            for letter in word:
                if letter in guessed_letters:
                    display_word += letter  # Show guessed letter
                else:
                    display_word += "_"     # Hide unguessed letter

            print("\nWord:", display_word)
            print("Attempts remaining:", attempts)

            # Check if the word has been fully guessed
            if "_" not in display_word:
                guessed_word = True
                break

            # Get user input
            guess = input("Enter a letter: ").lower()

            # Validate input: must be a single alphabet letter
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue

            # Check if letter was already guessed
            if guess in guessed_letters:
                print("You already guessed that letter.")
                continue

            # Add guess to guessed letters list
            guessed_letters.append(guess)

            # Check if guess is in the word
            if guess not in word:
                print("Incorrect guess.")
                attempts -= 1  # Reduce attempts for wrong guess
            else:
                print("Correct guess.")

        # End-of-game messages
        if guessed_word:
            print("\nYou guessed the word correctly:", word)
        else:
            print("\nNo attempts remaining.")
            print("The correct word was:", word)

        # Ask the user if they want to play again
        choice = input("\nWould you like to try again? (y/n): ").lower()
        if choice != "y":
            play_again = False  # Exit the game loop

    print("\nProgram terminated.")

# Start the game
word_game()

