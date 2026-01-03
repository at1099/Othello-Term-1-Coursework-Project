"""
Docstring for ai

Module used to duplicate board for an AI turn simulation
"""
import copy
import random
import game_engine as g
import components as c

def check_ai_can_win(board):
    """
    Docstring for check_ai_can_win
    
    Checks every move AI can play and stops if one is a winning move
    """
    size = len(board)
    for row in range(size):
        for column in range(size): #iterates through all squares on the board
            #checks if current coordinates are a legal move
            if board[row][column] == 'None ' and c.legal_move('Light', (row,column), board):
                simulated_board = copy.deepcopy(board) #makes a copy of the board to simulate a move
                g.change_counters('Light', 'Dark ', (row, column), simulated_board)
                dark_c, _ = g.count_counters(simulated_board) #counts counters
                if dark_c == 0: #if no more black counters, then this is a winning move
                    return True, (row, column)
    return False, None

def find_best_move(board):
    """
    Docstring for find_best_move
    
    Finds the move(s) for AI in the given position,
    that will result in the most counters for AI on the board
    """
    size = len(board)
    num_counters = 0
    best_move_coords = []
    for row in range(size):
        for column in range(size): #iterates through all squares on the board
            #checks if current coordinates are a legal move
            if board[row][column] == 'None ' and c.legal_move('Light', (row,column), board):
                simulated_board = copy.deepcopy(board) #makes a copy of board to simulate a move
                g.change_counters('Light', 'Dark ', (row, column), simulated_board)
                _, light_c = g.count_counters(simulated_board)
                #if there are more light counters now, this is a better move
                if light_c > num_counters:
                    num_counters = light_c #replace old values
                    best_move_coords = [(row,column)]
                #if there are the same light counters, add this to the list of best moves
                elif light_c == num_counters:
                    best_move_coords.append((row,column))
    if not best_move_coords: #no legal moves found
        return None
    best_move = random.choice(best_move_coords) #pick one random coordinate from best moves list
    return best_move
