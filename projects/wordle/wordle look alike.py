#generate random 5 letter words
#select a random 5 letter word as answer
#generate a grid
#let user input guess
#check if length is 5
#compare each letter user inputted with the answer
#colour code each letter with blue, red or orange
#repeat until 5 attempts or correct
#output congradulations

def comparing():
    for letter , actualLetter in zip(inp,answer):
            
        if letter in answer:
            #execute only when the letter is in the 
            if letter == actualLetter:
                    #output green when user inputted letter is in the same row and is correct
                 print(Back.GREEN + letter + Style.RESET_ALL , end = '')
            else:
                 print(Back.YELLOW + letter + Style.RESET_ALL , end = '')
        else:
            print(Back.RED + letter + Style.RESET_ALL , end = '')

    print('')


import colorama
from colorama import init
from colorama import Fore, Back, Style

import random

gameover = False
numb = 0
correct = 0
words = ["await", "baker", "cable", "dairy", "eager", "fable", "gamer", "hasty", "ideal", "jelly"]

answer = random.choice(words)

#outputs answer for testing
print(answer)

#allow user to input
inp = input()

#allow game to loop indefinitly 
while gameover == False:

    #permit user to try 5 times only
    if numb <6:

        #confirms user input is indeed 5 letters only
        while len(inp) != 5:

            #allow user to input
            inp = input()
        
        #compare user input with answer
        comparing()


        if inp == answer:
            print('you guessed correct')
            gameover == True

        inp = ''

        numb = numb + 1

    else:
        gameover == True

        