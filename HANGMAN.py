# AUTHORS: GROUP3 - DAVEY | CAYAT | PIDAL | QUILANG | SALVA | MAGURA
# A word guessing game made in python
# HANGMAN

import random
import time

print("""
====================================== WELCOME TO ======================================""")  
time.sleep(0.8)
print('________________________________________________________________________________________')
print("""
88                                                                            
88                                                                            
88                                                                            
88,dPPYba,  ,adPPYYba, 8b,dPPYba,   ,adPPYb,d8 88,dPYba,,adPYba,  ,adPPYYba, 8b,dPPYba,  
88P'    "8a ""     `Y8 88P'   `"8a a8"    `Y88 88P'   "88"    "8a ""     `Y8 88P'   `"8a  
88       88 ,adPPPPP88 88       88 8b       88 88      88      88 ,adPPPPP88 88       88  
88       88 88,    ,88 88       88 "8a,   ,d88 88      88      88 88,    ,88 88       88 
88       88 `"8bbdP"Y8 88       88  `"YbbdP"Y8 88      88      88 `"8bbdP"Y8 88       88  
                                    aa,    ,88                                
                                     "Y8bbdP"   """)
print('________________________________________________________________________________________\n')
time.sleep(0.8)
print('                By Group 3 - Davey, Cayat, Pidal, Quilang, Salva, Magura    ')
time.sleep(0.08)
print('________________________________________________________________________________________\n')
time.sleep(1.5)

# WORD BANK 
easy =['Dog', 'Cat', 'Pig', 'Cow', 'Bat', 'pie', 'ham', 'egg', 'jam', 'bun', 'act', 'eye', 'axe', 'bay', 'bee', 'bed', 'rug', 'pan', 'fan', 'key', 'hip', 'fly', 'art', 'sum', 'jet', 'ice', 'wet', 'dry', 'lap', 'try']
normal = ['Snake', 'Tiger', 'Llama', 'Horse', 'Shark', 'pizza', 'fruit', 'melon', 'bacon', 'bread', 'junks', 'juicy', 'quirk', 'banjo', 'chuck', 'broom', 'couch', 'table', 'chair', 'stove', 'brick', 'disco', 'stock', 'mouse', 'arrow', 'flock', 'guard', 'ruler', 'plate', 'trust']
hard = ['Chicken', 'Giraffe', 'Penguin', 'Ostrich', 'Octopus', 'ability', 'pretzel', 'pancake', 'lobster', 'popcorn', 'jacuzzi', 'quizzes', 'buzzsaw', 'frizzly', 'puzzled', 'plunger', 'curtain', 'shelves', 'bedding', 'pitcher', 'imagine', 'history', 'quality', 'protect', 'sustain', 'academy', 'village', 'warning', 'factory', 'violent']

# RANDOMIZES WORDS FOR EASY MODE
def get_word_easy():
    word = random.choice(easy)
    return word.upper()

# RANDOMIZES WORDS FOR NORMAL MODE
def get_word_normal():
    word = random.choice(normal)
    return word.upper()

# RANDOMIZES WORDS FOR HARD MODE
def get_word_hard():
    word = random.choice(hard)
    return word.upper()

# THE GAME
def play(word):
    word_completion = '_' * len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6
    print(display_hangman(tries))
    print(word_completion)
    print('\n')
    while not guessed and tries > 0:
        guess = input('Please guess a letter or word: ').upper()
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print(f'You already guessed the letter {guess}! Try something else.')
            elif guess not in word:
                print(f'{guess} is not in the word.')
                tries -= 1
                guessed_letters.append(guess)
            else:
                print(f'Good job, {guess} is in the word!')
                guessed_letters.append(guess)
                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                word_completion = "".join(word_as_list)
                if '_' not in word_completion:
                    guessed = True
        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print(f'You already guess the word {guess}! Try something else')
            elif guess != word:
                print(f'{guess} is not in the word.')
                tries -= 1
                guessed_words.append(guess)
            else:
                guessed = True
                word_completion = word
        else:
            print('Not a valid guess. Try again')
        print(display_hangman(tries))
        print(word_completion)
        print('\n')
    if guessed:
        print("""=================================== CONGRATULATIONS! ===================================""")
        print("""                      You guessed the word! You won the game! :D""")
        print("""========================================================================================""")
    else:
        print("""-------------------------------------- GAME OVER! --------------------------------------""")
        print(f'        Oh no! You ran out of tries, the word was {word}. Try again next time! :<')
        print("""----------------------------------------------------------------------------------------""")

# DISPLAYS THE HANGMAN
def display_hangman(tries):
    stages = [  """
                                    ----------
                                    |        | 
                                    |        O
                                    |       \\|/
                                    |        |
                                    |       / \\
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        O
                                    |       \\|/
                                    |        |
                                    |       / 
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        O
                                    |       \\|/
                                    |        |
                                    |       
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        O
                                    |       \\|
                                    |        |
                                    |       
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        O
                                    |        |
                                    |        |
                                    |       
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        O
                                    |       
                                    |        
                                    |      
                                    |
                                    -
                """,
                """
                                    ----------
                                    |        | 
                                    |        
                                    |       
                                    |        
                                    |       
                                    |
                                    -
                """,
    ]
    return stages[tries]

# OPTION OF DIFFICULTY
def main():
    print("""
                                Select difficulty:
                                A. Easy
                                B. Normal
                                C. Hard  
    """)
    while True:
        difficulty = input('                             Enter letter of choice: ').upper()
        if difficulty in ('A', 'B', 'C'):
            if difficulty == 'A':
                print('________________________________________________________________________________________\n')
                print('Lets play hangman!')
                time.sleep(0.5)
                print('Easy mode selected, the word to guess has 3 letters.')
                word = get_word_easy()
                play(word)
            if difficulty == 'B':
                print('________________________________________________________________________________________\n')
                print('Lets play hangman!')
                time.sleep(0.5)
                print('Normal mode selected, the word to guess has 5 letters.')
                word = get_word_normal()
                play(word)
                
            if difficulty == 'C':
                print('________________________________________________________________________________________\n')
                print('Lets play hangman!')
                time.sleep(0.5)
                print('Hard mode selected, the word to guess has 7 letters.')
                word = get_word_hard()
                play(word)
        play_again()
def play_again():
    while True:
        ask_play = input('Do you wish to play again? ').lower()
        if ask_play == 'y' or ask_play == 'yes':
            print('________________________________________________________________________________________\n')
            main()
        elif ask_play == 'n' or ask_play == 'no':
            print('Oh, ok :(')
            time.sleep(0.5)
            print('Quiting...')
            quit()
        else:
            print('Please answer with yes or no.')
    
# THIS STARTS THE WHOLE GAME
if __name__ == '__main__':
    main()

# AUTHORS: GROUP3 - DAVEY | CAYAT | PIDAL | QUILANG | SALVA | MAGURA
# A word guessing game made in python
# HANGMAN