import random

def less_stones_on_board(current_board, next_move):
    """ Returns True if there are fewer stones on the next_move board than on the current_board"""
    # count 0 in currentBoard and nextMove
    zeros_current = current_board.count(0)
    zeros_next = next_move.count(0)
    if zeros_next == zeros_current:
        return False
    else:
        return True

def winning_move_possible(new_moves, turn):
    """ Returns True if there is a move where turn can win, False otherwise. """
    for move in new_moves:
        if (turn in move) and (turn * (-1) not in move):
            return True
    return False

def is_winning_move(move, turn):
    """ Checks if there is a winning move possible. """
    if (turn in move) and (turn * (-1) not in move):
        return True
    else:
        return False

def start_simulation(board, player_turn, game, identifier):
    """ Simulates one run for the given board. turn is the opposite of the turn of the actual player. """
    actual_player = player_turn * (-1)
    opposite_player = player_turn
    still_running = True
    current_board = board[:]
    turn = player_turn
    no_progress = 0

    while still_running:
        if identifier == 'alq':
            new_moves, paths = game.return_valid_new_boards(current_board, turn)
        else:
            new_moves, paths, removers = game.return_valid_new_boards(current_board, turn)

        # check if one can win the game with the next move
        if (turn == actual_player) and (winning_move_possible(new_moves, turn)):
            return 1
        if (turn == opposite_player) and (winning_move_possible(new_moves, turn)):
            return 0

        # make the next random move if the if-statements do not apply
        next_move = random.choice(new_moves)

        # check if progress was made (fewer stones on the board)
        if not less_stones_on_board(current_board, next_move):
            no_progress = no_progress + 1
        else:
            no_progress = 0

        # if 30 moves no progress call it a tie so return 0
        if no_progress == 30:
            return 0
        current_board = next_move
        turn = turn * (-1)

def get_ai_move_mc_tree_search(game, turn, depth, identifier):
    """ Returns the move the Monte Carlo Tree Search algorithm has chosen. """
    # Get next possible moves
    if identifier == 'alq':
        legal_moves, paths = game.return_valid_new_boards(game.current_board, turn)
    else:
        legal_moves, paths, removers = game.return_valid_new_boards(game.current_board, turn)

    # check if a winning move possible and return that
    for myIndex in range(len(legal_moves)):
        if is_winning_move(legal_moves[myIndex], turn):
            if identifier == 'alq':
                return legal_moves[myIndex], paths[myIndex]
            else:
                return legal_moves[myIndex], paths[myIndex], removers[myIndex]

    # create a list to count the wins for every possible move in the next round
    wins = []
    for i in range(len(legal_moves)):
        wins.append(0)

    # make depth times simulations
    for move in legal_moves:
        for i in range(depth):
            # get Index of this move
            move_index = legal_moves.index(move)
            # outcome is 1 if it was a win and 0 if it was a loss or a tie
            outcome = start_simulation(move, turn * (-1), game, identifier)
            # add to wins list
            wins[move_index] = wins[move_index] + outcome

    # calculate probabilities
    probabilities = []
    for i in range(len(legal_moves)):
        probabilities.append(wins[i] / depth)

    # return the move with the best winning probability
    best_move_index = probabilities.index(max(probabilities))
    if identifier == 'alq':
        return legal_moves[best_move_index], paths[best_move_index]
    else:
        return legal_moves[best_move_index], paths[best_move_index], removers[best_move_index]