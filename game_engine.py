"""
Docstring for game_engine

Module used to run an offline text based version of Othello for 2 players
"""
import components as c
def cli_coords_input(size):
    """
    Docstring for cli_coords_input
    
    Used to get and validate an input coordinate move from a player
    """
    correct = False
    while not correct:
        try: #keeps trying to receive a user input for coordinates until valid input received
            raw = input("Enter row and column separated by a space: ")
            col, row = map(int, raw.split()) #switch for ease of iteration later
            user_input = (row-1, col-1)
            if isinstance(user_input, tuple) and len(user_input)==2 and isinstance(user_input[0], int) and isinstance(user_input[1], int) and 0<=row<=size and 0<=col<=size:
                correct = True
            else:
                print("Incorrect input, try again")
        except ValueError:
            print("Incorrect input, try again")

    return user_input

def exists_legal_move(colour, board):
    """
    Docstring for exists_legal_move
    
    Iterates through every move on the board until a legal one is found, returning True,
    otherwise False is returned
    """
    size = len(board)
    for row in range(size):
        for column in range(size): #iterates through all squares
            if c.legal_move(colour, (row, column), board): #tests each one to see if it is a legal move
                return True
    return False

def change_counters(colour, opponent, coordinate, board):
    """
    Docstring for change_counters
    
    Changes all counters caught between a player's move and their other counters
    to the correct colour
    """
    row, column = coordinate
    size = len(board)

    poss_dirs = [(1,1), (1,0), (0,1), (1,-1), (-1,1), (-1,0), (0,-1), (-1,-1)]

    for dir1, dir2 in poss_dirs: #checks all possible directions
        new_row, new_column = row+dir1, column+dir2
        captured = []
        while 0<=new_row<size and 0<=new_column<size and board[new_row][new_column] == opponent:
            captured.append((new_row, new_column))
            new_row += dir1
            new_column += dir2

        #if only enemy counters between selected coordinate and another current colour, 
        #with no spaces, changes all counters to current colour
        if 0<=new_row<size and 0<=new_column<size and board[new_row][new_column] == colour: 
            for r, col in captured:
                board[r][col] = colour
    board[row][column] = colour #sets original coordinate to correct colour

def count_counters(board):
    """
    Docstring for count_counters
    
    Counts number of white and dark counters on the board and returns the values
    """
    size = len(board)
    dark_count = 0
    light_count = 0
    for row in range(size):
        for column in range(size): #iterates through all squares
            if board[row][column] == 'Dark ': #counts which are dark and light
                dark_count += 1
            elif board[row][column] == 'Light':
                light_count += 1
    return dark_count, light_count

def simple_game_loop():
    """
    Docstring for simple_game_loop

    Used to run the text based game, will alternate player's turns,
    and validate their inputs until the game is over and a winner is output
    """
    print("Welcome to Othello!\n")
    board = c.initialise_board()
    move_counter = 60
    current_player = 'Dark '
    other_player = 'Light'
    failed_turn_count = 0 #initialises variables and welcomes user
    while move_counter > 0 and failed_turn_count <= 2:
        c.print_board(board) #outputs board if game is not over
        if exists_legal_move(current_player, board): #checks legal move exists
            failed_turn_count = 0
            move_made = False
            while not move_made: #repeats until user inputs valid coordinates
                print(current_player.strip(), "make your move")
                user_input = cli_coords_input(len(board))
                print(user_input)
                if c.legal_move(current_player, user_input, board):
                    change_counters(current_player, other_player, user_input, board)
                    move_made = True
                else:
                    print("This is not a valid move, try again")

            move_counter -= 1
        else: #if no legal moves possible
            print("No legal moves for", current_player.strip(), "switching players")
            failed_turn_count += 1
        #changes turns
        current_player, other_player = other_player, current_player

    dark_count, light_count = count_counters(board) #counts counters for end of game
    if dark_count > light_count: #outputs appropriate message
        print("Game Over, dark had", dark_count, "counters and light had", light_count, "counters, dark wins!!")
    elif light_count > dark_count:
        print("Game Over, dark had", dark_count, "counters and light had", light_count, "counters, light wins!!")
    else:
        print("Game Over, you got", dark_count, "counters, its a draw!")

if __name__ == "__main__":
    simple_game_loop()
