"""
Docstring for components

Module for setting up an Othello game
"""
def initialise_board(size=8):
    """
    Docstring for initialise_board
    
    A function for setting up the board of a specified size (default is 8)
    """
    board = []
    for _ in range(size):
        row = []
        for _ in range(size): #iterate through board, make every square None
            row.append('None ')
        board.append(row)
    mid1 = size // 2 - 1
    mid2 = size // 2

    board[mid1][mid1] = 'Light' #change all central squares to Othello layout
    board[mid1][mid2] = 'Dark '
    board[mid2][mid1] = 'Dark '
    board[mid2][mid2] = 'Light'

    return board

def print_board(board):
    """
    Docstring for print_board
    
    A function to output a text based version of the board
    """
    size = len(board)

    #print column numbers
    print("       ", end="")  #spacing before column numbers
    for col in range(size):
        print(col+1, end="       ")
    print("\n")

    #print each row with row number
    for i in range(size):
        print(i+1,  end="    ")  #row number
        print(" | ".join(board[i]))
        if i < size - 1:
            print("     " + "-" * (size * 8 - 4))

    print(" ")

def legal_move(colour, coordinate, board):
    """
    Docstring for legal_move

    Finds out if the input move for the current player is allowed in the rules of Othello
    """
    row, column = coordinate
    size = len(board)

    if board[row][column] != 'None ': #moves can only be played in empty squares
        return False

    if colour == 'Light':
        opponent = 'Dark '
    else:
        opponent = 'Light'

    poss_dirs = [(1,1), (1,0), (0,1), (1,-1), (-1,1), (-1,0), (0,-1), (-1,-1)]

    for dir1, dir2 in poss_dirs: #checks all possible directions
        new_row, new_column = row+dir1, column+dir2

        has_opponent_between = False
        #checks that there are only opponents between 2 of the current player's counters
        while 0<=new_row<size and 0<=new_column<size:
            if board[new_row][new_column] == opponent:
                has_opponent_between = True
                new_row += dir1
                new_column += dir2
            elif board[new_row][new_column] == colour and has_opponent_between:
                return True
            else:
                break

    return False
