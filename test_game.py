"""
Docstring for test_game

Module for testing AI functionality in several cases
"""
import copy
from ai import find_best_move
import components as c
import game_engine as g

def empty_board(size=8):
    """
    Docstring for empty_board
    
    Sets up board with no counters in it
    """
    return [['None ' for _ in range(size)] for _ in range(size)]

def full_board(size=8, counter='Light'):
    """
    Docstring for full_board
    
    Sets up board full of counters
    """
    return [[counter for _ in range(size)] for _ in range(size)]

def partial_board():
    """
    Docstring for partial_board

    Test for how AI handles on a smaller board
    """
    board = empty_board()
    board[3][3] = 'Dark '
    board[4][4] = 'Light'
    return board

#test empty board: any cell is valid
def test_find_best_move_empty_board(monkeypatch):
    """
    Docstring for test_find_best_move_empty_board
    
    Test for Ai's choice on an empty board
    """
    board = empty_board()
    # Patch legal_move to allow all positions as legal
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: True)

    move = find_best_move(board)

    # On an empty board, any cell is now a valid move
    assert move in [(i, j) for i in range(8) for j in range(8)]


#test full board: no legal moves
def test_find_best_move_full_board(monkeypatch):
    """
    Docstring for test_find_best_move_full_board
    
    Test for AI's response to a full board with no legal moves
    """
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: False)
    board = full_board()
    move = find_best_move(board)
    assert move is None or move == ()

#test single legal move
def test_find_best_move_single_option(monkeypatch):
    """
    Docstring for test_find_best_move_single_option
    
    Test for if the AI can find the only valid move
    """
    board = empty_board()
    board[0][0] = 'Light'
    board[1][1] = 'Dark '

    #patch legal_move to allow only (0,1)
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: pos == (0,1))

    move = find_best_move(board)
    assert move == (0,1)

#test multiple equally good moves
def test_multiple_best_moves(monkeypatch):
    """
    Docstring for test_multiple_best_moves
    
    Test if the AI will pick a random move, if several moves are equally good
    """
    board = partial_board()

    #patch functions to make two moves equally good
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: pos in [(2,3),(3,2)])
    monkeypatch.setattr(g, "change_counters", lambda player, opponent, pos, board: None)
    monkeypatch.setattr(g, "count_counters", lambda board: (2,2))

    move = find_best_move(board)
    assert move in [(2,3),(3,2)]

#test that best move increases Light counters
def test_best_move_increases_light_count(monkeypatch):
    """
    Docstring for test_best_move_increases_light_count
    
    Test that the AI picks the move that increases light counters the most
    """
    board = partial_board()

    def fake_change_counters(player, opponent, pos, board):
        board[pos[0]][pos[1]] = 'Light'

    def fake_count_counters(board):
        light = sum(row.count('Light') for row in board)
        dark = sum(row.count('Dark ') for row in board)
        return dark, light

    monkeypatch.setattr(g, "change_counters", fake_change_counters)
    monkeypatch.setattr(g, "count_counters", fake_count_counters)

    move = find_best_move(board)
    simulated_board = copy.deepcopy(board)
    g.change_counters('Light', 'Dark ', move, simulated_board)

    _, old_light = fake_count_counters(board)
    _, new_light = fake_count_counters(simulated_board)
    assert new_light >= old_light

#test edge and corner moves
def test_edge_and_corner_moves(monkeypatch):
    """
    Docstring for test_edge_and_corner_moves
    
    Test that the AI can do corner and edge moves
    """
    board = empty_board()

    #allow only corners
    corners = [(0,0),(0,7),(7,0),(7,7)]
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: pos in corners)

    move = find_best_move(board)
    assert move in corners

#test return type is tuple of length 2
def test_return_type():
    """
    Docstring for test_return_type

    Test that AI selects a move that is a tuple of length 2
    """
    board = empty_board()

    move = find_best_move(board)
    if move:  # skip if None
        assert isinstance(move, tuple)
        assert len(move) == 2
        assert all(isinstance(i, int) for i in move)

#test no moves returns None or empty tuple
def test_no_moves(monkeypatch):
    """
    Docstring for test_no_moves
    
    Test that AI returns None of empty tuple when no moves available
    """
    board = empty_board()
    monkeypatch.setattr(c, "legal_move", lambda player, pos, board: False)
    move = find_best_move(board)
    assert move is None or move == ()
