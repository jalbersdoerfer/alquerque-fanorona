import alquerque as alq
import random
import fanorona as fan


# gets all the possible new boards after a legal move, the AI chooses one of them randomly and returns
# the board and the corresponding path for printing the move
def get_AI_move_random_alq(currentBoard, player_turn):
    legal_moves, paths = alq.return_valid_new_boards(currentBoard, player_turn)
    myIndex = random.choice(range(len(legal_moves)))
    return legal_moves[myIndex], paths[myIndex]


def get_AI_move_random_fan(currentBoard, player_turn):
    legal_moves, paths = fan.return_valid_new_boards(currentBoard, player_turn)
    myIndex = random.choice(range(len(legal_moves)))
    return legal_moves[myIndex], paths[myIndex]


# returns true if there is a move where turn can win, false otherwise
def winning_move_possible(newMoves, turn):
    for move in newMoves:
        if (turn in move) and (turn * (-1) not in move):
            return True
    return False


# returns True if there are fewer stones on the nextMove board than on the currentBoard
def less_stones_on_board(currentBoard, nextMove):
    # count 0 in currentBoard and nextMove
    zerosCurrent = currentBoard.count(0)
    zerosNext = nextMove.count(0)
    if zerosNext == zerosCurrent:
        return False
    else:
        return True


# simulates one run for the given board. playerTurn is the opposite of the turn of the actual player
def start_simulation(board, playerTurn, game):
    actual_player = playerTurn * (-1)
    opposite_player = playerTurn
    stillRunning = True
    currentBoard = board[:]
    turn = playerTurn
    noProgress = 0

    while stillRunning:
        newMoves = []
        if game == 0:
            newMoves, paths = alq.return_valid_new_boards(currentBoard, turn)
        if game == 1:
            newMoves, paths = fan.return_valid_new_boards(currentBoard, turn)
        # check if one can win the game with the next move
        if (turn == actual_player) and (winning_move_possible(newMoves, turn)):
            return 1
        if (turn == opposite_player) and (winning_move_possible(newMoves, turn)):
            return 0

        # make the next random move if the if-statements do not apply
        nextMove = random.choice(newMoves)

        # check if progress was made (fewer stones on the board)
        if not less_stones_on_board(currentBoard, nextMove):
            noProgress = noProgress + 1
        else:
            noProgress = 0

        # if 30 moves no progress call it a tie so return 0
        if noProgress == 30:
            return 0
        currentBoard = nextMove
        turn = turn * (-1)


# checks if a move is a winning move
def is_winning_move(move, turn):
    if (turn in move) and (turn * (-1) not in move):
        return True
    else:
        return False


# the game variable is either 0 for alquerque or 1 for fanorona
def get_AI_move_mc_tree_search(currentBoard, player_turn, depth, game):
    legal_moves = []
    paths = []
    if game == 0:
        legal_moves, paths = alq.return_valid_new_boards(currentBoard, player_turn)
    if game == 1:
        legal_moves, paths = fan.return_valid_new_boards(currentBoard, player_turn)

    # check if a winning move possible and return that
    for myIndex in range(len(legal_moves)):
        if is_winning_move(legal_moves[myIndex], player_turn):
            return legal_moves[myIndex], paths[myIndex]

    # create a list with the same length for the wins
    wins = []
    for i in range(len(legal_moves)):
        wins.append(0)

    # make depth times simulations
    for move in legal_moves:
        for i in range(depth):
            # getIndex of this move
            moveIndex = legal_moves.index(move)
            # outcome is 1 if it was a win and 0 if it was a loss or a tie
            outcome = start_simulation(move, player_turn * (-1), game)

            # add to wins list
            wins[moveIndex] = wins[moveIndex] + outcome

    # calculate probabilities
    probabilities = []
    for i in range(len(legal_moves)):
        probabilities.append(wins[i] / depth)

    # return the move with the best winning probability
    best_move_index = probabilities.index(max(probabilities))
    return legal_moves[best_move_index], paths[best_move_index]
