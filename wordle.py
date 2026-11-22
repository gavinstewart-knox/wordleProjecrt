
# ============================================================
# 1. APPLICATION DATA
# ============================================================

application_data = {
    'possible_words': [],
    'player_guesses': [],
    'secret_word': '',
    'guesses_remaining': 6,
    'game_status': [False, False, False, False, False]
}

with open("words.private.txt", "r", encoding="utf-8") as file:
    words = file.read()
application_data['possible_words'] = words.splitlines()

from rich.console import Console
from rich.style import Style
from rich.text import Text
from rich.padding import Padding
from time import sleep
console = Console()

colorTable = {
    "green": Style.parse("bold white on #6ca965"),
    "yellow": Style.parse("bold white on #c8b653"),
    "gray": Style.parse("bold white on #787c7f"),
    "currentTurn": Style.parse("bold white on #B0B6BA"),
    "upcoming": Style.parse("bold white on #212121")
}
# ============================================================
# 2. YOUR ORIGINAL FUNCTION
# ============================================================

#this function checks an inputted word to make sure it's a string and that it's 5 letters long without any special characters or spaces.
# the function takes anything as an argument, but it is meant to be the user's answer from an input function.
# The function returns either True or False if it is valid or not.
def validateUserAnswer(answer):
    #first makes sure that the answer is a string
    if type(answer) != str:
        print("answer is not a string. Try again")
        sleep(1.5)
        deleteLines(2)
        return False
    
    #makes sure that the answer is exactly 5 characters long
    if len(answer) != 5:
        print("answer was not 5 characters long, please try again.")
        sleep(1.5)
        deleteLines(2)
        return False

    #makes sure that the answer consists only of letters
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for char in answer.lower():
        if char not in alphabet:
            print("please make sure your answer only consists of letters.")
            sleep(1.5)
            deleteLines(2)
            return False

    if not answer.lower() in words:
        print("guess not in our word list")
        sleep(1.5)
        deleteLines(2)
        return False
    
    #passed all tests, return True. The answer can move on for now.
    return True


# validateUserAnswer("15day") #returns false and prints "please make sure your answer only consists of letters."
# validateUserAnswer(["fifteen"]) #returns false and prints "answer is not a string. Try again"
# validateUserAnswer("soup") #returns false and prints "answer was not 5 characters long, please try again."
# validateUserAnswer("donut") #returns true and doesn't print anything.
# #please note that the function does not sanitize the string in any way, you would have to do that after using the function or while checking the answer.

# ============================================================
# 3. FUNCTION COLLECTED FROM CLASSMATE #1
# ============================================================

import random #program doesn't work without any possible words
#It picks a random index value in the given dictonary and returns it
def get_secret_word(data):
    word = random.choice(data)
    return word
#testing
# application_data["secret_word"] = get_secret_word(application_data['posible_words']) # activating function for testing purposes.
# application_data['secret_word'] = get_secret_word(application_data['game_status']) # testing alternate functions then designs
# print(application_data["secret_word"]) # proof of functionality
#first print, word 3.123, expected
#second print, word, 2 expected
#future tests, results display expected functions, each activation picks a random index value.
#alt test worked as when I changed one of the values of game status to True, there was a 1/6 chance to return True instead of false.

# ============================================================
# 4. FUNCTION COLLECTED FROM CLASSMATE #2
# ============================================================

# function takes a word and says how accurate it is to the secret word, and makes a list out of it
    # Accepts a five letter all lowercase string and a dictionary with secret_word as a key
    # Returns a list that contains the accuracy of each letter.
def evaluate_guess(word, any_dictionary):
    output = ['gray', 'gray', 'gray', 'gray', 'gray']
    secret = []
    guess = []
    unguessed_pool = []
    # stores the guess in the guess list
    for x in any_dictionary['secret_word']:
        secret.append(x)
        unguessed_pool.append(x)
    # stores the secret word in the secret list
    for x in word:
        guess.append(x.lower())
    # compares the secret and guess list to find correct letters
    for x in range(len(secret)):
        # compares the values to check if it's in the right position
        if guess[x] == secret[x]:
            output[x] = ("green") 
            unguessed_pool.remove(guess[x])
    # checks to see if a letter from guess list is in secret list
    for x in range(len(secret)):
        if output[x] != 'green':
            if guess[x] in unguessed_pool:
                output[x] = ("yellow")
                unguessed_pool.remove(guess[x])
    return output

# ============================================================
# 5. FUNCTION COLLECTED FROM CLASSMATE #3
# ============================================================

# TODO: Paste the complete function written by a classmate.
# Keep its original documentation comments.
# Test the function and understand its inputs and outputs.


# ============================================================
# 6. ADDITIONAL FUNCTIONS (OPTIONAL)
# ============================================================

# this function changes the game status of appdata to be in a new format that is more useful to my program.
# takes in the application data and returns NOTHING!!@!@!!!
def SetupGame(appData):
    appData['guesses_remaining'] = 6
    appData['player_guesses'] = []
    statusTemplate = ['gray','gray','gray','gray','gray']
    appData['game_status'] = [statusTemplate.copy() for i in range(6)]
    application_data["secret_word"] = get_secret_word(application_data['possible_words'])


# this function will run after every time the user takes a guess. It will add the user's guess and it's evaluation to the app data, and then subtract 1 from the guesses left
def UpdateGameData(appData, userGuess, userGuessAccuracy):
    appData['player_guesses'].append(userGuess)
    appData['game_status'][(appData['guesses_remaining'] * -1)] = userGuessAccuracy
    appData['guesses_remaining'] -=1


#you wont believe it, this function takes a user's turn
def TakeUserTurn(appData):
    while True:
        userGuess = input()
        if validateUserAnswer(userGuess):
            break
    guessAccuracy = evaluate_guess(userGuess, appData)
    UpdateGameData(appData, userGuess, guessAccuracy)


#checks if the user won
def CheckWin(appData):
    for guess in appData['player_guesses']:
        if guess.lower() == appData['secret_word']:
           return True
    return False

#this function handles the creation of a word to be displayed with colors
def ColorizeWord(word: str, wordColors: list):
    finalText = Text("")
    for i, letter in enumerate(word):
        finalText.append(f" {letter} ", style=colorTable[wordColors[i]])
    return finalText


#this function will delete a number of lines above so the program is very concise in the terminal
def deleteLines(num):
   for _ in range(num):
      print('\033[1A', end='\x1b[2K', flush=True)


#this function takes the user's guesses and their 
def RenderBoard(appData):
    print("------------------")
    for i, line in enumerate(appData['game_status']):
        if i < len(appData['player_guesses']):
            console.print(Padding.indent(ColorizeWord(appData['player_guesses'][i].upper(), line), 1))
        elif i == len(appData['player_guesses']):
            console.print(Padding.indent(Text("               ", style=colorTable['currentTurn']), 1))
        else:
            console.print(Padding.indent(Text("               ", style=colorTable['upcoming']), 1))
    print("------------------")


#inpuit positive number my goat ive used this functionm for almost every project so far
def inputPositiveNumber(prompt: str, canBeFloat: bool = False):
  isStupid = True
  while isStupid:
    num = input(prompt)
    if num == "done":
      return "done"
    if canBeFloat:
      try:
        if float(num) > 0:
          isStupid = False
          return(float(num))
        else:
          print("please make sure your number is positive")
      except(ValueError):
        print("Please make sure you input a real number")
    else:
      try:
        if int(num) > 0:
          isStupid = False
          return(int(num))
        else:
          print("please make sure your number is positive")
      except(ValueError):
        print("please make sure your number is an integer")
    sleep(1.5)
    deleteLines(2)


#this function will display the menus that are used to start and exit and replay the game
def display_menu(options, returnNumber: bool):
    print("========================")
    if type(options) == dict:
      options = list(options)
    for i, option in enumerate(options):
      print(f"{i+1}. {option}")
    print("========================")
    while True:
        userSelection = inputPositiveNumber("")
        deleteLines(1)
        if not isinstance(userSelection, int):
            print("that is not a valid option.")
            continue

        if userSelection > len(options):
            print("that is not a valid option.")
        elif returnNumber:
            deleteLines(2+len(options))
            return userSelection
        else:
            deleteLines(2+len(options))
            return options[userSelection - 1]
        sleep(1.5)
        deleteLines(1)




# ============================================================
# 7. MAIN APPLICATION
# ============================================================
console.print(" W  O  R  D  L  E ", style=colorTable['green'])

startingOption = display_menu(["Play Game","Exit"],True)
if startingOption == 2:
   exit()
while True:
    SetupGame(application_data)
    RenderBoard(application_data)
    while application_data['guesses_remaining'] > 0:
        TakeUserTurn(application_data)
        deleteLines(9)
        RenderBoard(application_data)
        if CheckWin(application_data):
            print("You win!")
            break
    else:
        print(f"Out of guesses. The word was {application_data['secret_word']}.")
    endGameOption = display_menu(["Play Again?","Exit"],True)
    if endGameOption == 2:
       exit()
    deleteLines(9)