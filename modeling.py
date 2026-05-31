#tetris pieces in row col style
tetris_pieces = [
    { ((0,0), (0,1), (0,2), (0,3)): [(0,0), (0,1), (0,2), (0,3)], ((0,0), (1,0), (2,0), (3,0)):[(3,0)]},
    { ((0,0), (0,1), (1,0), (1,1)): [(1,0), (1,1)]},
    { ((0,1), (1,0), (1,1), (1,2)): [(1,0), (1,1), (1,2)], ((0,0), (1,0), (1,1), (2,0), (1,1)):[(2,0), (1,1)], ((0,0), (0,1), (0,2), (1,1)):[(0,2), (1,1)], ((0,0),(0,1),(0,2),(1,1)):[(1,1),(0,0),(0,2)], ((0,1), (1,0), (1,1), (2,1)):[(1,0), (2,1)] },
    { ((0,1), (0,2), (1,1), (1,0)):[(1,0), (1,1), (0,2)], ((0,0), (1,0), (1,1), (2,1)):[(1,0), (2,1)]  },
    { ((0,0),(0,1),(1,1), (1,2)):[(0,0), (1,1), (1,2)], ((0,1), (1,1), (1,0), (2,0)): [(1,1), (2,0)] },
    { ((0,0),(1,0), (1,1), (1,2)):[(1,0), (1,1), (1,2)], ((0,0), (0,1), (1,0), (2,0)):[(2,0),(0,1)], ((0,0), (0,1), (0,2), (1,2)):[(1,2), (0,0), (0,1)], ((0,1), (1,1), (2,1), (2,0)):[(2,0), (2,1)]},
    { ((0,2), (1,2), (1,1), (1,0)):[(1,0), (1,1), (1,2)], ((0,0),(1,0),(2,0),(2,1)):[(2,0),(2,1)], ((0,0), (0,1), (0,2), (1,0)):[(1,0), (0,1), (0,2)], ((0,0), (0,1), (1,1),(2,1)):[(2,1),(0,0)]   }                                                                                         
]

def print_piece(piece):
    board = [[" " for i in range(4)] for i in range(4)]
    for row, col in piece:
        board[row][col] = "#"

    print()
    for row in board:
        print("".join(row))
    board = [[" " for i in range(4)] for i in range(4)]

def print_board(board):
    s = "| "
    for index,char in enumerate(board):
        s += char + " "
        if (index+1)%10 == 0:
            print(s + "|")
            s = "| "
    print("|---------------------|")

def find_col_board(board):
    col_board = []
    colms = {i:"" for i in range(20)}
    for index, char in enumerate(board):
        col = index%10
        colms[col] = colms[col] + char 
    for col in colms:
        block_index = colms[col].find("#")
        block_index = 20 if block_index == -1 else block_index
        col_board.append(block_index)
    return col_board

def find_board(piece_indexses, outer_indexses, list_board, col_board):
    piece_columns = {}
    for index in outer_indexses:
        piece_columns[col_board[index%10]-index//10] = (index,col_board[index%10])
    max_height_differnece = min(piece_columns)
    max_height = piece_columns[max_height_differnece][1]-1

    index_of_max_height = piece_columns[max_height_differnece][0]
    new_index = 10*max_height + index_of_max_height%10
    for index in piece_indexses:
        possible_placement = new_index + (index-index_of_max_height)
        if possible_placement < 0:
            return "GAME OVER"
        list_board[possible_placement] = "#"
    new_board = "".join(list_board)
    
    row = ""
    row_index = 0
    for index, char in enumerate(new_board):
        row += char
        if (index+1)%10 == 0:
            if row.count("#") == 10:
                new_board = "          " + new_board[:row_index] + new_board[row_index + 10:]
            row_index = index+1
            row = ""

    final_row = "".join([new_board[i] for i in range(10)])    
    return new_board

def find_dimentions(piece):
    max_col = 0
    max_row = 0
    for row, col in piece:
        if row > max_row:
            max_row = row
        if col > max_col:
            max_col = col
    return (max_row,max_col)

def possible_moves(board,piece_dict):
    possible_boards = []
    for piece in piece_dict:
        piece_dim = find_dimentions(piece)
        start_indexses = []
        for i in range(10):
            start_indexses.append(i) if i + (piece_dim[1]) < 10 and board[i] != "#" else None
        if len(start_indexses) == 0:
            return "GAME OVER"
        for index in start_indexses:
            list_board = list(board)
            piece_indexses = [index + 10*row + col for row, col in piece]
            outer_indexses = [index + 10*row + col for row, col in piece_dict[piece]]
            possible_boards.append(find_board(piece_indexses,outer_indexses,list_board,find_col_board(list_board)))

    return possible_boards

import sys
board = "".join([" " for i in range(200)])
new_boards = []
print_board(board)
for piece_dict in tetris_pieces:
    boards = possible_moves(board, piece_dict)
    for b in boards:
        # if b != "GAME OVER":
        #     print_board(b)
        # else:
        #     print(b)
        new_boards.append(b)
with open("tetrisout.txt","w") as file:
    for n in new_boards:
        file.writelines(n + "\n")


