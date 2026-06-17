import random

def hangman():
    words = ["python", "hangman", "programming", "developer", "codealpha"]
    secret_word = random.choice(words).lower()
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6
    word_display = ["_"] * len(secret_word)
    
    print("\n🎯 Welcome to Hangman!")
    print("Guess the word one letter at a time.")
    print("You have 6 incorrect guesses allowed.\n")
    
    while incorrect_guesses < max_incorrect and "_" in word_display:
        print("Word: " + " ".join(word_display))
        print(f"Incorrect guesses: {incorrect_guesses}/{max_incorrect}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        
        guess = input("\nEnter a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter.\n")
            continue
            
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.\n")
            continue
            
        guessed_letters.append(guess)
        
        if guess in secret_word:
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    word_display[i] = guess
            print(f"✅ Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.\n")
    
    # Game result
    if "_" not in word_display:
        print("\n🎉 Congratulations! You guessed the word:", secret_word)
        print("You win! 🏆")
    else:
        print("\n💀 Game Over! You've run out of guesses.")
        print(f"The secret word was: {secret_word}")
        print("Better luck next time! 🤞")

if __name__ == "__main__":
    hangman()