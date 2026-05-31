#tetris pieces in row col style
import random
import threading
import ast
from time import perf_counter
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
            orientation_indexses = {}
            for orientation in piece:
                piece_indexses = (i + 10*row + col for row, col in orientation)
                outer_indexses = [i + 10*row + col for row, col in piece[orientation]]    
                orientation_indexses[piece_indexses] = outer_indexses
            all_start_pos[(i,piece_index)] = orientation_indexses
            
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
    return (max_row,max_col)

moves_table = {}
def possible_moves(board,col_board,piece_dict,piece):
    list_board = list(board) 
    if (board, str(piece_dict)) in moves_table:
        return moves_table[(board, str(piece_dict))]
    possible_boards = []
    for piece in piece_dict:
        piece_dim = find_dimentions(piece)
        start_indexses = []
        for i in range(10):
            start_indexses.append(i) if i + (piece_dim[1]) < 10 and board[i] != "#" else None
        if len(start_indexses) == 0:
            return [("GAME OVER", 0)]
        for index in start_indexses:
            list_board = list(board)
            piece_indexses = [index + 10*row + col for row, col in piece]
            outer_indexses = [index + 10*row + col for row, col in piece_dict[piece]]
            possible_boards.append(find_board(piece_indexses,outer_indexses,list_board,col_board))
    moves_table[(board, str(piece_dict))] = possible_boards
    return possible_boards
def stratergy_score(coefficient_array, board, lines_cleared):
    if len(board) < 200:
        return -9999999
    line_score = points_to_lines[lines_cleared]*coefficient_array[0]

    number_of_holes = 0

    column_board = find_col_board(list(board), board)
    
    for index, char in enumerate(board):
        if char == " ":
            new_index = index - 10
            while new_index >= 0 and board[new_index] == " ":
                new_index -= 10
            if board[new_index] == "#" and new_index >= 0:
                number_of_holes += 1


    # row_score = row_flow*coefficient_array[5]
    # col_score = col_flow*coefficient_array[6]

    # lowest_col_score =  abs(20-min(column_board))*coefficient_array[7]
    
    number_of_holes = number_of_holes
    hole_score = number_of_holes*coefficient_array[1]

    number_of_pits = 0
    for col in column_board:
        if col == 20:
            number_of_pits += 1
    pit_score = number_of_pits*coefficient_array[2]

    number_of_adj_columns = 0
    for index, col in enumerate(column_board):
        if index == (len(column_board)-1):
            continue
        number_of_adj_columns += abs(col-column_board[index+1])

    adjs_col_score = number_of_adj_columns*coefficient_array[3]

    total_height_score = sum(column_board)*coefficient_array[4]


    std_score = statistics.stdev(column_board)*coefficient_array[5]
    
    return adjs_col_score + total_height_score + pit_score + hole_score + line_score + std_score

     
fitness_games = []
def watch_game(coeff_array):
    board = "".join([" " for i in range(200)])
    points = 0
    col_board = find_col_board(list(board), board)
    while board != "GAME OVER":
        print_board(board)
        piece = random.randint(0,6)
        moves = possible_moves(board, col_board, tetris_pieces[piece],piece)
        scores = {stratergy_score(coeff_array,new_board[0], new_board[1]):new_board for new_board in moves}
        new_board = scores[max(scores)]
        if new_board == "GAME OVER":
            break
        try:
            points += new_board[1]
        except:
            print(new_board)
        board = new_board[0]
        col_board = find_col_board(list(board), board)
    return points
def play_game(coeff_array):

    board = "".join([" " for i in range(200)])
    points = 0
    col_board = find_col_board(list(board), board)
    while board != "GAME OVER":
        piece = random.randint(0,6)
        moves = possible_moves(board, col_board, tetris_pieces[piece],piece)
        scores = {stratergy_score(coeff_array,new_board[0], new_board[1]):new_board for new_board in moves}
        new_board = scores[max(scores)]
        if new_board == "GAME OVER":
            break
        try:
            points += new_board[1]
        except:
            print(new_board)
        board = new_board[0]
        col_board = find_col_board(list(board), board)
    return points
gen_index = 0

to = []
def fitness(coeff_array):
    global fitness_games, gen_index
    start = perf_counter()
    fitness_games = []
    total_points = 0
    for i in range(5):
        s = play_game(coeff_array)
        total_points +=  s 
    gen_index += 1
    print(gen_index%POPULATION_SIZE, coeff_array,total_points/5)
    to.append(perf_counter()-start)
    return total_points/5
 
POPULATION_SIZE = 100

NUM_CLONES = 10
TOURNAMENT_SIZE = 10
TOURNAMENT_WIN_PROBABILITY = .75
MUTATION_RATE = .4
NUMBER_OF_COEFFICIENTS = 6


#breeding grounds

def create_firstgeneration():
    global POPULATION_SIZE
    gen = []
    for i in range(POPULATION_SIZE):
        coeff_array = [random.choice([1,-1])*random.random() for i in range(NUMBER_OF_COEFFICIENTS)]
        # coeff_array += [(random.random()*3 + 1) for i in range(NUMBER_OF_COEFFICIENTS//2)]
        gen.append(coeff_array)

    return gen
def load_generation():
    k = {}
    with open("saved.txt", "r") as file:
        k =  ast.literal_eval(file.read())
    return k
def load_generation_list():
    k = {}
    with open("saved.txt", "r") as file:
        k =  ast.literal_eval(file.read())
    return [ast.literal_eval(i) for i in k]
    

def breed(mother, father):
    global CROSSOVER_LOCATIONS, MUTATION_RATE
    child = []
            
    #add mother index
    for i in range(NUMBER_OF_COEFFICIENTS):
        child.append(random.choice([mother[i],father[i]]))
            
    if random.random() < MUTATION_RATE:
        rand_index = random.randint(0,len(child)-1)
        child[rand_index] = random.choice([1,-1])*random.random()  #if rand_index < NUMBER_OF_COEFFICIENTS//2 else (random.random()*3 + 1)
    return child


def create_new_gen(old_gen_dict, clone):
    global TOURNAMENT_SIZE, POPULATION_SIZE, TOURNAMENT_WIN_PROBABILITY
    
    new_gen = clone
    while len(new_gen) < POPULATION_SIZE:
        sample = random.sample(list(old_gen_dict),TOURNAMENT_SIZE*2)
        sample = {i: old_gen_dict[i] for i in sample}

        tournament = [i for i, _ in sorted(sample.items(), key=lambda x: x[1], reverse=True)][0:TOURNAMENT_SIZE]
        parent1 = None
        for parent in tournament:
            if random.random() < TOURNAMENT_WIN_PROBABILITY:
                parent1 = parent
                break

        tournament = [i for i, _ in sorted(sample.items(), key=lambda x: x[1], reverse=True)][TOURNAMENT_SIZE::]
        parent2 = None
        for parent in tournament:
            if random.random() < TOURNAMENT_WIN_PROBABILITY:
                parent2 = parent
                break

        possible_child = breed(ast.literal_eval(parent1),ast.literal_eval(parent2))
        if possible_child not in new_gen:
            new_gen.append(possible_child)
    return new_gen
user_input = ""
while True:
    user_input = input("Do you want to (L)Load a previous generation or create a (N)New generation?")
    if user_input == "N" or user_input == "L":
        break

curr_gen = create_firstgeneration() if user_input == "N" else load_generation_list()
genn_number = 0

if user_input == "L":
    gen_dict = load_generation()
    sorted_gen = list(gen_dict)
    while user_input != "C":
        user_input = input("Do you want to (C)Continue with the breeding or (S)Save the generation or (W)Wach a game of the best stratergy in this generation?")
        if user_input == "S":
            with open("saved.txt", "w") as file:
                file.write(str(gen_dict))
        elif user_input == "W":
            print("total score: ", watch_game(ast.literal_eval(sorted_gen[0])))
        elif user_input != "C":
            print("NOT A VALID CHOICE!")
        if user_input == "C":
            gen_dict = create_new_gen(gen_dict,[ast.literal_eval(i) for i in sorted_gen[0:NUM_CLONES]])
            break
    user_input = ""

while genn_number < 20:
    gen_dict = {str(key):fitness(key) for key in curr_gen}
    gen_sorted = sorted(gen_dict.items(), key=lambda x: x[1], reverse=True)
    gen_sorted = {k:v for k, v in gen_sorted}
    sorted_gen = list(gen_sorted)
    if genn_number%1 == 0:
        print("generation: ",genn_number," max score achived in generation ", max(gen_dict.values()), "coefficients of max ", sorted_gen[0], "averege score of generation ", sum(gen_sorted.values())/POPULATION_SIZE)
        print(len(gen_dict))
        while user_input != "C":
            user_input = input("Do you want to (C)Continue with the breeding or (S)Save the generation or (W)Wach a game of the best stratergy in this generation?")
            if user_input == "S":
                with open("saved.txt", "w") as file:
                    file.write(str(gen_sorted))
            elif user_input == "W":
                print("total score: ", watch_game(ast.literal_eval(sorted_gen[0])))
            elif user_input != "C":
                print("NOT A VALID CHOICE!")
            if user_input == "C":
                user_input = ""
                break
    curr_gen = create_new_gen(gen_dict,[ast.literal_eval(i) for i in sorted_gen[0:NUM_CLONES]])
    genn_number += 1




        
        



