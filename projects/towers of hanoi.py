def stackGen():
    global size
    
    stack = []
    for i in range(size):
        stack.append(None)
    
    return stack

def initialPlace():
    global topA 

    topA = topA + 1
    board[0][0] = disc5
    topA = topA + 1
    board[0][1] = disc4
    topA = topA + 1
    board[0][2] = disc3
    topA = topA + 1
    board[0][3] = disc2
    topA = topA + 1
    board[0][4] = disc1
    


    
    # board[0] = discs


def push(stack, item):
    global top
    if top == size:
        print('error, stack full')
    else:
        top = top + 1
        stack[top] = item

    return stack

def pop(stack):
    global top
    if top == -1:
        print('cant pop, stack empty')
    else:
        itemToReturn = stack[top]
        top = top - 1

        return itemToReturn
    

disc1 = '    #    '
disc2 = '   ###   '
disc3 = '  #####  '
disc4 = ' ####### '
disc5 = '#########'

discs = [disc1, disc2, disc3, disc4, disc5]

size = 5
topA = -1
topB = -1
topC = -1
gameover = False

top = [topA,
       topB,
       topC
       ]

A = stackGen()
B = stackGen()
C = stackGen()

board = [ 
    A,
    B,
    C
]

initialPlace()

print(board)


while gameover == False:
    hold =''

    moveFrom = input('Where to move from: ')
    moveTo = input('Where to move to: ')

    if moveFrom == A:
        

   
    top = top + 1
    hold = pop(moveFrom) 
    # push(moveTo, hold) 
    print(hold)
    
    if len(C) == 5:
        gameover = True

    




# def print_towers(towers):
#     print("\nCurrent Towers:")
#     for name in ["A", "B", "C"]:
#         print(f"{name}: {towers[name]}")
#     print("-" * 30)

# def is_valid_move(towers, from_tower, to_tower):
#     if not towers[from_tower]:
#         return False  # Cannot move from an empty tower
#     if not towers[to_tower]:
#         return True   # Can move to an empty tower
#     return towers[from_tower][-1] < towers[to_tower][-1]  # Smaller on bigger

# def hanoi_game(num_discs=4):
#     # Initialize towers
#     towers = {
#         "A": list(reversed(range(1, num_discs + 1))),  # [4, 3, 2, 1]
#         "B": [],
#         "C": []
#     }

#     move_count = 0
#     print("Welcome to Towers of Hanoi!")
#     print("Move all discs from Tower A to Tower C.")
#     print("Enter moves in the format: A C (to move from A to C)")
#     print_towers(towers)

#     while towers["C"] != list(reversed(range(1, num_discs + 1))):
#         move = input("Your move (e.g., A C): ").strip().upper().split()

#         if len(move) != 2 or move[0] not in towers or move[1] not in towers:
#             print("❌ Invalid input. Please enter moves like 'A C'.")
#             continue

#         from_tower, to_tower = move

#         if is_valid_move(towers, from_tower, to_tower):
#             disk = towers[from_tower].pop()
#             towers[to_tower].append(disk)
#             move_count += 1
#             print(f"✅ Moved disk {disk} from {from_tower} to {to_tower}")
#         else:
#             print("❌ Invalid move. Cannot place larger disc on smaller one or move from empty tower.")

#         print_towers(towers)

#     print(f"🎉 Congratulations! You completed the game in {move_count} moves.")
#     optimal = 2 ** num_discs - 1
#     print(f"Optimal moves: {optimal}")
#     if move_count == optimal:
#         print("🔥 Perfect game!")

# # Run the game
# if __name__ == "__main__":
#     hanoi_game()
