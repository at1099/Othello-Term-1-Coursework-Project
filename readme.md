# User Instructions (how to run)
After installing all correct dependancies stated in manual.doc, the flask_game_engine.py file should be run. The server can then be joined, either by a single person using the basic IP, or by hosting it on the specific IP of the computer it is running on (this is explained in manual.doc). The game is played by selecting an appropriate square, in turn with the AI.

# components.py
## initialise_board function
### Description
A function used to set up an Othello board of a chosen input size.
It iterates the input number of times for both rows and columns and fills all with 'None ', before setting up the starting Othello counters in the centre.
### Flowchart
![initialise_board flowchart](flowcharts/initialise_board.png)
## print_board function
### Description
A function used to output the Othello board to the user.
It starts by outputting the top row of numbers to help the user locate coordinates, I chose to start these numbers at 1 because it is more traditional, making it easier for the user to understand and play the game. The function then iterates through all the rows in the board, outputting the index + 1 at the start of each row and using spacing of | inbetween squares. However, I chose not to use this function, in favour of buttons to make the game more interactive and simple to use.
### Flowchart
![print_board flowchart](flowcharts/print_board.png)
## legal_move function
### Description
A function used to find if a certain coordinate is an allowed move by the rules of Othello.
The function checks each possible direction that the opposing sandwhich pieces could be in, I found this was more efficient than other methods For example, finding the location of all opposing pieces to try and guess which pieces the player is trying to sandwhich. The function keeps moving in a certain direction if it keeps finding opposing pieces until it gets to a piece of the original colour, if this occurs it returns True to show that the move is valid. Otherwise, if it comes to any empty pieces, or a piece the same colour before an opposing piece, it tries another direction until it is successful or exhausts all possible directions and returns False.
### Flowchart
![legal_move flowchart](flowcharts/legal_move.png)

# game_engine.py
## cli_coords_input function
### Description
A function that accepts a user input of the coordinates the player would like to play in next.
It works by using a try-except statement inside a while loop, so that it keeps prompting the user to input coordinates until they input coordinates of the correct format. However, it is not used in the final stage of the game because the use of the request function from the Flask module is much more efficient and effective.
### Flowchart
![cli_coords_input flowchart](flowcharts/cli_coords_input.png)
## exists_legal_move function
### Description
A function that checks if there exists a possible legal move for the current player.
It iterates through each square on the board and runs the legal_move function and returns True if legal_move also returns True, otherwise it returns False.
### Flowchart
![exists_legal_move flowchart](flowcharts/exists_legal_move.png)
## change_counters function
### Description
A function that changes all counters to the correct colour after a successful move is made.
This function runs off similar logic to the legal_move function. It checks all directions and if it encounters an opposing player's counter immediately, and the trail of opposing player's counters ends with a counter of the same colour as the original (with no empty spaces inbetween), it changes them all to their new colour.
### Flowchart
![change_counters flowchart](flowcharts/change_counters.png)
## count_counters function
### Description
A function used to determine the final score of a game.
This function is always called at the end of a game. It creates 2 variables to store the number of light and dark coloured counters, and then iterates through each square on the board, either adding 1 to the light count, dark count or neither until it reaches the end of the board. When the function arrives here, it returns the count variables to the main code.
### Flowchart
![count_counters flowchart](flowcharts/count_counters.png)

# ai.py
## check_ai_can_win function
### Description
A function used to find out if the AI can win (by taking over all dark counters on the board) in the next turn. 
It works by simulating every possible move on the board that it could make, and stopping if it finds one that means that there are no enemy counters left. If not then it returns False.
### Flowchart
![check_ai_can_win flowchart](flowcharts/check_ai_can_win.png)
## find_best_move function
### Description
A function that finds which move(s) will give the AI the most counters on the board.
Iterates through all possible moves on the board, and then counts the number of counters it has in each case. If the amount with the current move is more than previous, it will overwrite the best_move list to add the new coordinates, but if the amount of counters with the current move is equal, it appends the coordinates to the list. If several elements are in the list at the end, the AI chooses one at random.
### Flowchart
![find_best_move flowchart](flowcharts/find_best_move.png)

# flask_game_engine.py
## player turn function
### Description
The main function used to simulate each turn.
It works by initially checking if the maximum number of turns have been taken, or both of the previous turns have been unsuccessful to see if the game is over. If not, it waits for the user to press on a square, and stores the result in 2 coordinate variables. Assuming this was successful (if not an error message is sent), the function uses legal_move to verify the user's selection. If the legal_move function returns False, the program outputs an error message to the console to inform the user to try again. Otherwise, the function uses change_counters to change the board and sends the updated version to the html file to display on the screen. Before the next turn, the function checks if there is an available next move by using exists_legal_move. If there is no legal move, 1 is added to the failed_turn_count, and if this results in a failed_turn_count of 2, the game ends and final scores are calculated. If not, the game continues. I found this was easier than trying to preserve the failed_turn_count variable, because it was more resource efficient.
### Flowchart
![player_turn flowchart](flowcharts/player_turn.png)
## save function
### Description
A function used to save the current gamestate in a text file, so that it can be resumed at a later date. It is run by the user pressing the save button on the screen.
The save function creates a dictionary, with the name of each variable (as a string) as the key and the data contained in the variable as the value. The function then opens the specified save file and writes all the data in the dictionary into it. This is the most resource efficient way of saving data, because json files are very easy to read from and take up very little storage space, but the information inside allows the entire board to be recreated any time.
### Flowchart
![save flowchart](flowcharts/save.png)
## load function
### Description
A function used to load data from the save file so that it can be used by the game again. It is run by the user pressing the load button on the screen.
Initially, the function checks that the save file has been created, because if the system tried to open a file that does not exist, it would cause an error. If the file does exist, it is opened and read, so that all its data is put back into the dictionary format from the save function. The variables are then reassigned with their values, and a success message is relayed.
### Flowchart
![load flowchart](flowcharts/load.png)
## perform_ai_move function
## Description
A function that runs alongside the player's move as their opponent.
It works by first checking that it is the correct turn for AI to play, and then that there is a possible move for it to play. If these are True, AI uses algorithms from the AI.py file to find the best move in the circumstance. Otherwise, play goes to the player and failed_turn_count gets one added to it. In the original plan flowchart (shown below), I intended to have a function which would block an opposing player's potetial winning move. However, this used too much pocessing power and was rarely useful, because to block the opposing player's move, the ai would also need to be able to play this move.
## Flowchart
![AI flowchart](flowcharts/AI_flowchart.png)