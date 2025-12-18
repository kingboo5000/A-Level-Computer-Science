def initialStack(size):
    stack = []
    for i in range(size):
        stack.append(None)
    
    return stack

def push(stack, item):
    global top
    if top == size:
        print('error, stack full')
    else:
        top = top + 1
        stack[top] = item

    return stack

def pop():
    global top
    if top == -1:
        print('cant pop, stack empty')
    else:
        itemToReturn = myStack[top]
        top = top - 1

        return itemToReturn


#size = int(input('Enter size: '))
size = 5
myStack = initialStack(size)
top = -1
#item = input('Enter item: ')

#push(item)
push(myStack, 'ham')
push(myStack, 'salt')
push(myStack, 'cheese')
push(myStack, 'sausage')
pop()
push(myStack, 'lasagna')


print(myStack)