balance = 0
End = False
option = ''
deposit = 0

def checkBalance(balance):
    print('balance =' , balance)

def Deposit(balance):
    deposit = int(input('Enter deposit amount: '))
    balance = balance + deposit
    print('balance =' , balance)

    # return balance

def Withdraw(balance):
    withdraw = input('Enter withdraw value: ')
    balance -= withdraw
    print('balance =' , balance)

    return balance

print('-----ATM-----')
print('1. Check balance')
print('2. Deposit')
print('3. Withdraw')
print('4. Exit')




while End == False:
    option = int(input('Choose an option from 1-4: '))

    if option == 1:
        checkBalance(balance)

    elif option == 2:
        Deposit(balance)

    elif option == 3:
        Withdraw(balance)

    elif option == 4:
        print('Thanks for using')
        End == True

    else:
        print('Error')

