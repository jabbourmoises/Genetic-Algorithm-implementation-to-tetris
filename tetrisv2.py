#tetris pieces in row col style
import random
import threading
import ast
from time import perf_counter
import math
import statistics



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

col_board_table = {}
def find_col_board(board,str_board):
    if str_board in col_board_table:
        return col_board_table[str_board]
    col_board = []
    colms = {i:"" for i in range(10)}
    for index, char in enumerate(board):
        col = index%10
        colms[col] = colms[col] + char 
    for col in colms:
        block_index = colms[col].find("#")
        block_index = 20 if block_index == -1 else block_index
        col_board.append(block_index)
    col_board_table[str_board] = col_board
    return col_board

points = {0:0,1:40, 2:100, 3:300, 4:1200}
points_to_lines = {0:0, 40:1, 100:2, 300:3, 1200:4}

all_start_pos = {}
def all_start_post_generation():
    for i in range(10):
        for piece_index, piece in enumerate(tetris_pieces):
            for orientation in piece:
                piece_indexses = [i + 10*row + col for row, col in orientation]
                outer_indexses = [i + 10*row + col for row, col in piece[orientation]]    
                all_start_pos[(i,orientation)] = (piece_indexses,outer_indexses)
                
all_start_post_generation()
                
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
    rows_cleared = 0
    for index, char in enumerate(new_board):
        row += char
        if (index+1)%10 == 0:
            if row.count("#") == 10:
                rows_cleared += 1
                new_board = "          " + new_board[:row_index] + new_board[row_index + 10:]
            row_index = index+1
            row = ""  
    return (new_board, points[rows_cleared])

dim_board = {}
def find_dimentions(piece):
    if piece in dim_board:
        return dim_board[piece]
    max_col = 0
    max_row = 0
    for row, col in piece:
        if row > max_row:
            max_row = row
        if col > max_col:
            max_col = col
    dim_board[piece] = (max_row,max_col)
    return (max_row, max_col)

moves_table = {}
def possible_moves(board,col_board,piece_dict):
    list_board = list(board) 
    if (board, str(piece_dict)) in moves_table:
        return moves_table[(board, str(piece_dict))]
    possible_boards = []
    for piece in piece_dict:
        piece_dim = find_dimentions(piece)
        start_indexses = []
        for i in range(10):
            start_indexses.append(i) if i + piece_dim[1] < 10 and board[i] != "#" else None
        if len(start_indexses) == 0:
            return [("GAME OVER", 0)]
        for index in start_indexses:
            list_board = list(board)
            piece_indexses, outer_indexses = all_start_pos[index, piece]  
            possible_boards.append(find_board(piece_indexses,outer_indexses,list_board,col_board))
    moves_table[(board, str(piece_dict))] = possible_boards
    return possible_boards

board = [ [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", "#", "#", "#", " ", " ", " ", " ", " "],
          [" ", " ", "#", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", "#", " ", "#", " ", " ", " ", " ", " "],
          ["#", "#", "#", "#", "#", "#", "#", "#", "#", " "],
         ]

def list_to_string(list_board):
    board = ""
    row = ""
    for l in list_board:
        for index, char in enumerate(l):
            row += char
        board += row
        row = ""

    return board

board = list_to_string(board)
col_board = find_col_board(list(board),board)

