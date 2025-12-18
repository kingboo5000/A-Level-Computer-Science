#import requests
#word = requests.get('https://random-word-api.vercel.app/api?words=200&length=5')


import random
import colorama
from colorama import init
from colorama import Fore, Back, Style


def grid():
    
        print("-----Enter your guess-----"),
        for line in guess:
             print(line)
    


guess = [
'▮'+'▮'+'▮'+'▮'+'▮',
'▮'+'▮'+'▮'+'▮'+'▮',
'▮'+'▮'+'▮'+'▮'+'▮',
'▮'+'▮'+'▮'+'▮'+'▮',
'▮'+'▮'+'▮'+'▮'+'▮',
'▮'+'▮'+'▮'+'▮'+'▮'
]
  



#guess1 = Back.GREEN + guess1 #+ Style.RESET_ALL
#guess1 = Back.GREEN + guess1 + Style.RESET_ALL , end = ''

turn = 0
gameover = False
#generate random 5 letter words
word = ['tails','water','ducks','input']
#select a random 5 letter word as answer
answer = random.choice(word)
#generate a grid
grid()

#let user input guess
#check if length is 5

while turn < 7:
    uinp = input('Enter your 5 letter guess: ')

    while len(uinp) != 5:
        print('Error')
        uinp = input('Enter your 5 letter guess: ')

    #replace user's input into the grid
    guess[turn] = ''

    for i in range(5):
        if uinp[i] == answer[i]:
            guess[turn] = guess[turn] + Back.GREEN + uinp[i] + Style.RESET_ALL

        elif uinp[i] in answer:
            guess[turn] = guess[turn] + Back.YELLOW + uinp[i] + Style.RESET_ALL

        else:
            guess[turn] = guess[turn] + Back.RED + uinp[i] + Style.RESET_ALL

        if uinp == answer:
             gameover == True 

        

    turn += 1


    grid()
#compare each letter user inputted with the answer


#colour code each letter with blue, red or orange
#repeat until 5 attempts or correct
#output congradulations
