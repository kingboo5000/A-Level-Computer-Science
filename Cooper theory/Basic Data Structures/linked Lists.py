def traverse():
    global currentPointer
    while currentPointer != None:#Null
        print(linkedList[currentPointer]['data'])
        currentPointer = linkedList[currentPointer]['pointer']


def addtostart(item):
    global start
    global nextFree

    linkedList[nextFree]['data'] = item
    tempStart = start
    start = nextFree
    tempPointer = linkedList[nextFree]['pointer']
    linkedList[nextFree]['pointer'] = tempStart
    nextFree = tempPointer




   


    # # inputdata = input('Enter data to input: ')
    # linkedList[currentPointer]['data'] == inputdata
    # nextFree = linkedList[currentPointer]['pointer']
    
# def addStart(item):
#     global start
#     global nextFree
#     linkedList[nextFree]['data'] == item
#     temp = linkedList[nextFree]['pointer']
#     linkedList[nextFree]['pointer'] == start
#     start = temp

    # pass

def removal():
    pass


linkedList = [
    {'data':'Carrot', 'pointer': 1},
    {'data':'Banana', 'pointer': 2},
    {'data':'Sausage', 'pointer': 3},
    {'data':'Cheese', 'pointer': 4},
    {'data':'Apple', 'pointer': None},
    {'data':'=', 'pointer': 6},
    {'data':'=', 'pointer': 7},
    {'data':'=', 'pointer': 8},
    {'data':'=', 'pointer': 9},
    {'data':'=', 'pointer': None}
  ]
  
  
start = 0

nextFree = 5

currentPointer = start

End = False


traverse()
addtostart('sandwich')
traverse()

# while End != True:
#     traverse()
#     choose = int(input('1 = add, 2 = remove: '))
#     if choose == 1:
#         addition("dog",0)
#     elif choose == 2:
#         removal()
#     elif choose == 'end':
#         End == True