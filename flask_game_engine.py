"""
Docstring for flask_game_engine

Module using Flask to connect to the html server,
validates moves from player and plays opponent AI moves,
runs until no moves available and game is over
"""
import time
import os
import json
from flask import Flask, render_template, request, jsonify
import components as c
import game_engine as g
import ai as a

app = Flask(__name__)
SAVE_FILE = "save.json"

#initialise all variables
board = c.initialise_board()
current_player = 'Dark '
other_player = 'Light'
move_counter = 60
failed_turn_count = 0

def check_game_end():
    """
    Docstring for check_game_end

    Checks if the game has ended, this is true if no legal moves exist,
    then calculates final score
    """
    global board
    #checks that both players cannot move
    if not g.exists_legal_move('Dark ', board) and not g.exists_legal_move('Light', board):
        dark_count, light_count = g.count_counters(board) #if so count counters
        #decides on and outputs the winner
        if dark_count == light_count:
            winner = "Draw"
        elif dark_count > light_count:
            winner = "Dark wins!!"
        else:
            winner = "Light wins!!"
        return{'finished': f"Game Over,Dark:{dark_count},Light:{light_count}.{winner}",'board':board}
    return None

def perform_ai_move():
    """
    Docstring for perform_ai_move

    Causes the AI to move
    Makes sure it is AI's turn, checks if AI can win and plays that move,
    or if not it plays the move that gets it the most counters on the board
    """
    global board, current_player, other_player, move_counter, failed_turn_count

    if current_player != 'Light': #checks that its the AI's move
        return {'status': 'fail', 'message': "Not AI's turn"}

    if g.exists_legal_move('Light', board): #if there is a legal move
        time.sleep(1)  #simulate thinking
        move_counter -= 1
        failed_turn_count = 0

        ai_can_win, coords = a.check_ai_can_win(board) #checks if ai can win
        if ai_can_win: #if so, plays winning move
            g.change_counters('Light', 'Dark ', coords, board)
        else:
            best_move = a.find_best_move(board) #otherwise plays best other move
            g.change_counters('Light', 'Dark ', best_move, board)

        #swap back to player
        current_player, other_player = other_player, current_player

        #skip player if no legal moves
        if not g.exists_legal_move('Dark ', board):
            failed_turn_count += 1
            current_player, other_player = other_player, current_player

        return {'status': 'success', 'board': board, 'player': current_player}
    else:
        #AI cannot move, skip turn
        failed_turn_count += 1
        current_player, other_player = other_player, current_player
        return {'status': 'success', 'board': board, 'player': current_player}


@app.route("/")
def index():
    """
    Docstring for index

    Render the index page and pass the current game board to the template
    """
    return render_template("index.html", game_board=board)

@app.route("/move")
def move():
    """
    Docstring for move

    Performs a move for the player
    Makes sure it is the player's turn, takes an input, 
    validates it and then changes counteres accordingly
    """
    global board, current_player, other_player, move_counter, failed_turn_count

    if current_player != 'Dark ': #checks it is the player's turn
        return jsonify({'status': 'fail', 'message': "Not your turn"})

    try:
        #tries to get x and y of mouse when clicked to turn into coordinates to use
        x = int(request.args.get("x")) - 1
        y = int(request.args.get("y")) - 1
    except ValueError:
        return jsonify({'status': 'fail', 'message': "Invalid coordinates"}) #error handling

    if c.legal_move('Dark ', (y, x), board): #checks if selected move is legal
        g.change_counters('Dark ', 'Light', (y, x), board) #if it is, counters are changed
        move_counter -= 1
        failed_turn_count = 0
        current_player, other_player = other_player, current_player #other player's turn

        #check if AI can move
        if g.exists_legal_move('Light', board):
            ai_result = perform_ai_move()
            return jsonify(ai_result)

        #if AI cannot move, check if both cannot move
        game_end = check_game_end()
        if game_end: #if True, game is over
            return jsonify(game_end)

        return jsonify({'status': 'success', 'board': board, 'player': current_player})
    else:
        return jsonify({'status': 'fail', 'message': "Illegal move"})

@app.route("/ai_move")
def ai_move():
    """
    Docstring for ai_move

    on AI's turn, runs perform_ai_move
    """
    return jsonify(perform_ai_move())

@app.route("/save")
def save():
    """
    Docstring for save

    Saves all data about the game state from the most significant variables into a save file
    """
    global board, current_player, other_player, move_counter, failed_turn_count
    data_dict = { #dictionary to link each variable's name to its value
        "board": board,
        "current_player": current_player,
        "other_player": other_player,
        "move_counter": move_counter,
        "failed_turn_count": failed_turn_count
    }
    with open(SAVE_FILE, "w", encoding='utf-8') as f:
        json.dump(data_dict, f) #writes all dictionary contents into .json file
    return jsonify({"status": "success", "message": "Game saved!"}) #relays message

@app.route("/load")
def load():
    """
    Docstring for load
    
    Takes data from a save file and loads it into the corresponding variables
    """
    global board, current_player, other_player, move_counter, failed_turn_count
    if not os.path.exists(SAVE_FILE): #checks file exists
        return jsonify({"status": "fail", "message": "No saved game found."})

    #opens file and loads all data into a new dictionary
    with open(SAVE_FILE, "r", encoding='utf-8') as f:
        data_dict = json.load(f)

    board = data_dict["board"] #assigns variables their values from the dictionary
    current_player = data_dict["current_player"]
    other_player = data_dict["other_player"]
    move_counter = data_dict["move_counter"]
    failed_turn_count = data_dict["failed_turn_count"]

    return jsonify({"status":"success","message":"Game loaded!","board": board,"player": current_player})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True) #runs game on port 5000
