import random  # Key Concept: random

def play_hangman():
    # Key Concept: lists (5 predefined words as requested by scope) [cite: 10, 12]
    word_list = ["python", "script", "coding", "intern", "matrix"]
    
    # Computer selects a secret word randomly
    secret_word = random.choice(word_list)
    
    # Track the correctly guessed letters (starts as underscores)
    # Key Concept: strings & lists [cite: 12]
    guessed_word = ["_"] * len(secret_word)
    
    # Track wrong guesses left and letters already tried
    attempts_left = 6  # Scope constraint: Limit incorrect guesses to 6 [cite: 11]
    guessed_letters = []

    print("--- Welcome to Hangman! ---")
    
    # Key Concept: while loop [cite: 12]
    while attempts_left > 0 and "_" in guessed_word:
        print(f"\nWord to guess: {' '.join(guessed_word)}")
        print(f"Attempts remaining: {attempts_left}")
        print(f"Letters guessed so far: {', '.join(guessed_letters)}")
        
        # Key Concept: input/output [cite: 11]
        guess = input("Guess a letter: ").lower().strip()
        
        # Validate user input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter! Try a different one.")
            continue
            
        # Add the guess to our history
        guessed_letters.append(guess)
        
        # Key Concept: if-else logic [cite: 12]
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
            # Reveal the letter in our hidden word list
            for index, letter in enumerate(secret_word):
                if letter == guess:
                    guessed_word[index] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            attempts_left -= 1  # Deduct an attempt

    # Check game over state
    if "_" not in guessed_word:
        print(f"\n🎉 Congratulations! You guessed the word: {secret_word}")
    else:
        print(f"\n💥 Game over! You ran out of attempts. The word was: {secret_word}")

# Run the game
if __name__ == "__main__":
    play_hangman()