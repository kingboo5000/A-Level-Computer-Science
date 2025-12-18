def initialqueue(size):
    queue = []
    for i in range(size):
        queue.append(None)
    #return queue, front and rear pointers
    return queue , -1, -1

def enqueue(queue, item):
    global rear
    #check if queue is full
    #if queue is full - output suitable message
    if rear == size:
        print('Invalid, queue full')
    #if queue not full - pass item into queue
    #increment rear by 1
    else:
        rear = rear + 1
        #place item at location rear
        queue[rear] = item 

        return rear


def dequeue():
    global front
    # check if queue is empty
    #if queue is empty - output suitable message
    if front == rear:
        print('error, queue is empty')
    #if queue is not empty - extract item out from queue
    else:
        front = front + 1
        queue[front] = None



size = 10

queue , front , rear = initialqueue(size)


enqueue(queue, 'cheese')
enqueue(queue, 'fries')
enqueue(queue, 'veggies')
enqueue(queue, 'sandwitch')

print(queue)

dequeue()
print(queue)

enqueue(queue, 'bacon')
print(queue)