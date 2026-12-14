

board = [
    [" ", "A", "B", "C", "D", "E", "F", "G", "H"],  # dont forget that this is the column label so it would be row 0
    ["8", " ", " ", " ", " ", " ", " ", " ", " "],
    ["7", " ", " ", " ", " ", " ", " ", " ", " "],
    ["6", " ", " ", " ", " ", " ", " ", " ", " "],
    ["5", " ", " ", " ", " ", " ", " ", " ", " "],
    ["4", " ", " ", " ", " ", " ", " ", " ", " "],
    ["3", " ", " ", " ", " ", " ", " ", " ", " "],
    ["2", " ", " ", " ", " ", " ", " ", " ", " "],
    ["1", " ", " ", " ", " ", " ", " ", " ", " "],
]

step = 0
going_up = True
moves = []

for col in range(8, 0, -1):  
    if going_up:
        rows = range(8, 0, -1) 
    else:
        rows = range(1, 9)      
    for row in rows:
        step += 1
        board[row][col] = step
        moves.append(board[0][col] + board[row][0]) 
    going_up = not going_up

for row in board:
    print("|", " | ".join(f"{cell:>2}" for cell in row), "|")

print("Moves:", " -> ".join(moves))
