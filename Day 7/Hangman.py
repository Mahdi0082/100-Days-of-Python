import dataclasses
import random
from words import words_list
from art import stages, logo

print(logo)

word = random.choice(words_list)

placeholder = ""

for i in range(len(word)):
    placeholder += "_"

print(placeholder)
game_over = False

correct = []
all_guesses = []
lives = 6
while not game_over:
    print(f"*** You have {lives} lives left ***")
    guess = input("Guess a letter ").lower()
    
    if guess in all_guesses:
        print(f"You've already guessed {guess}")
        
    all_guesses.append(guess)
    
    display = ""
    
    for i in word:
        if i == guess:
            display += i
            correct.append(guess)
        elif i in correct:
            display += i
        else:
            display += "_"
            
    if guess not in word and all_guesses.count(guess) == 1:
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        lives -= 1
        
    print(display)
    print(stages[lives])

    if "_" not in display:
        game_over = True
        print("You win")
    if lives == 0:
        game_over = True
        print(f"You lose! The correct word was: {word}")