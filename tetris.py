board = "".join([" " for i in range(200)])

tetris_pieces = [("## # #",(3,2)), ("# ## #",(3,2)), (" ### #", (3,2)), ("####", (1,4)), ("####", (2,2))]

def print_piece(piece, dim):
    row, col = dim
    s = ""
    for index,char in enumerate(piece):
        s += char
        if (index+1)%row == 0:
            print(s)
            s = ""

def print_board(board):
    s = "| "
    for index,char in enumerate(board):
        s += char + " "
        if (index+1)%10 == 0:
            print(s + "|")
            s = "| "
    print("|---------------------|")

def move_down_board(board, piece_indexses):
    # print("move")
    # print(piece_indexses)
    # print_board(board)
    # input()
    for index in piece_indexses[::-1]:
        board[index+10] = "#"
        board[index] = " "

def check_for_ground(board,piece_indexses, outer_indexses):
    for i in piece_indexses:
        if (i+10 >= len(board) or board[i+10] == "#") and i in outer_indexses:
            return True
        if(i + 10) >= len(board):
            return True
    return False

def find_new_board(board,piece,piece_dim,starting_index, col_board):
    list_board = list(board)
    piece_indexses = []
    outer_indexses = []
    # find piece indexses
    piece_row, piece_col = piece_dim
    for i, char in enumerate(piece):
        if char != "#":
            continue
        row = i%piece_col
        col = i//piece_col

        if (i + piece_col >= len(piece)) or piece[i+piece_col] != "#":
            outer_indexses.append(starting_index + row + 10*col)   
        piece_indexses.append(starting_index + row + 10*col)
    dif = (max(outer_indexses)//10) - (min(outer_indexses)//10)
    piece_col = {}
    for index in outer_indexses:
        possible_col = col_board[index%10]
        left_col = col_board[index%10-1]
        right_col = col_board[index%10+1]
        piece_col[col_board[index%10] if  != -1 and col_board[(index%10)+1] else 999] = index
    
    max_height_index = (min(piece_col))-1
    origin_block = piece_col[(max_height_index+1)]

    max_height_index = 19 if max_height_index > 19 else max_height_index
    new__index = max_height_index*10 + (origin_block)%10

    for index in piece_indexses:
        print()
        print(new__index,index,origin_block,max_height_index)
        print(piece_col)
        print_piece(piece,piece_dim[::-1])
        print(piece_indexses)
        list_board[new__index + (index-origin_block)] = "#"
    new_board = "".join(list_board)
    # row = ""
    # row_index = 0

    # for index, char in enumerate(new_board):
    #     row += char
    #     if (index+1)%10:
    #         if row == "##########":
    #             new_board = "          " + new_board[::row_index] + new_board[row_index + 10::]
    #         row_index = index+1
    #         row = ""

    return new_board 

def piece_possible_moves(board,piece,piece_dim, col_board):
    _, piece_col = piece_dim
    start_indexses = []
    for i in range(10):
        start_indexses.append(i) if i + (piece_col-1) < 10 else None
    possible_boards = []
    for s in start_indexses:
        t = find_new_board(board,piece,piece_dim,s, col_board)
        if t not in possible_boards:
            possible_boards.append(t)
    return possible_boards

def rotate_rows(rows):
    num_rows = len(rows)
    num_cols = len(rows[0])

    rotated_rows = []
    for col in range(num_cols):
        new_row = ''
        for row in range(num_rows):
            new_row += rows[row][col]
        rotated_rows.append(new_row)

    return rotated_rows

def rotate_rows_270(rows):
    num_rows = len(rows)
    num_cols = len(rows[0])

    rotated_rows = []
    for col in range(num_cols - 1, -1, -1):
        new_row = ''
        for row in range(num_rows):
            new_row += rows[row][col]
        rotated_rows.append(new_row)

    return rotated_rows

rotate_piece_hash_board = {}
def rotate_piece(s, dim):
    if (s, dim) in rotate_piece_hash_board:
        return rotate_piece_hash_board[(s,dim)]
    cols, rows = dim

    matrix = [list(s[i:i+cols]) for i in range(0, len(s), cols)]
    rotated_180 = s[::-1]
    
    rows_list = []
    temp = ""
    for i,c in enumerate(s):
        temp += c
        if (i+1)%(rows) == 0:
            rows_list.append(temp)
            temp = ""
    rotated_90 = "".join(rotate_rows(rows_list))

    rotate_rows_sub90 = "".join(rotate_rows_270(rows_list))
    rotate_piece_hash_board[(s,dim)] = [(s,dim),(rotated_90,(rows,cols)), (rotated_180, (cols, rows)), (rotate_rows_sub90, (rows, cols))]
    return list(set([(s,dim),(rotated_90,(rows,cols)), (rotated_180, (cols, rows)), (rotate_rows_sub90, (rows, cols))]))


new_boards = []
def find_col_board(board):
    col_board = []
    colms = {i:"" for i in range(20)}
    for index, char in enumerate(board):
        col = index%10
        colms[col] = colms[col] + char 
    for col in colms:
        col_board.append(colms[col].find("#"))
    return col_board

def possible_moves(board,piece,piece_dim):
    possible_moves = []
    col_board = find_col_board(board)
    for s,dim in rotate_piece(piece,piece_dim):
        possible_moves += piece_possible_moves(board,s,dim, col_board)
    return possible_moves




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
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          [" ", " ", " ", " ", "#", " ", " ", " ", " ", " "],
          ["#", "#", "#", "#", "#", "#", "#", "#", " ", " "],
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


        