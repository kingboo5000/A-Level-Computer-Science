#import requests
#word = requests.get('https://random-word-api.herokuapp.com/word?length=5')


import random
import colorama
from colorama import init
from colorama import Fore, Back, Style

def grid():
    grid = [
        print("-----Enter your guess-----"),
        print(guess1),
        print(guess2),
        print(guess3),
        print(guess4),
        print(guess5),
        print(guess6),
    ]


guess[
     '1'+'2'+'3'+'4'+'5',
     '▮'+'▮'+'▮'+'▮'+'▮',
     '▮'+'▮'+'▮'+'▮'+'▮',
     '▮'+'▮'+'▮'+'▮'+'▮',
     '▮'+'▮'+'▮'+'▮'+'▮',
     '▮'+'▮'+'▮'+'▮'+'▮'
]




#guess1 = Back.GREEN + guess1 #+ Style.RESET_ALL
#guess1 = Back.GREEN + guess1 + Style.RESET_ALL , end = ''
#generate random 5 letter words
word = ['tails','water','ducks','input']
#select a random 5 letter word as answer
answer = random.choice(word)
#generate a grid
grid()

#let user input guess
uinp = input('Enter your 5 letter guess: ')
#check if length is 5

while len(uinp) != 5:
    print('Error')
    uinp = input('Enter your 5 letter guess: ')

#replace user's input into the grid
guess = ''

for i in range(5):
    if uinp[i] == answer[i]:
       guess[i] = guess[i] + Back.GREEN + uinp[i] + Style.RESET_ALL

    elif uinp[i] in answer:
         guess[i] = guess[i] + Back.YELLOW + uinp[i] + Style.RESET_ALL

    else:
        guess[i] = guess[i] + Back.RED + uinp[i] + Style.RESET_ALL


grid()
#compare each letter user inputted with the answer


#colour code each letter with blue, red or orange
#repeat until 5 attempts or correct
#output congradulations
