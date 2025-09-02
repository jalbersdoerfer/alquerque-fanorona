# list with the indexes of the neighbours for each node
neighbourhoods = [[1, 9, 10], [0, 2, 10], [1, 3, 10, 11, 12], [2, 4, 12], [3, 5, 12, 13, 14], [4, 6, 14],
                  [5, 7, 14, 15, 16], [6, 8, 16], [7, 16, 17], [0, 10, 18], [0, 1, 2, 9, 11, 18, 19, 20],
                  [2, 10, 12, 20], [2, 3, 4, 11, 13, 20, 21, 22], [4, 12, 14, 22], [4, 5, 6, 13, 15, 22, 23, 24],
                  [6, 14, 16, 24], [6, 7, 8, 15, 17, 24, 25, 26], [8, 16, 26], [9, 10, 19, 27, 28], [10, 18, 20, 28],
                  [10, 11, 12, 19, 21, 28, 29, 30], [12, 20, 22, 30], [12, 13, 14, 21, 23, 30, 31, 32],
                  [14, 22, 24, 32], [14, 15, 16, 23, 25, 32, 33, 34], [16, 24, 26, 34], [16, 17, 25, 34, 35],
                  [18, 28, 36], [18, 19, 20, 27, 29, 36, 37, 38], [20, 28, 30, 38], [20, 21, 22, 29, 31, 38, 39, 40],
                  [22, 30, 32, 40], [22, 23, 24, 31, 33, 40, 41, 42], [24, 32, 34, 42],
                  [24, 25, 26, 33, 35, 42, 43, 44], [26, 34, 44], [27, 28, 37], [28, 36, 38], [28, 29, 30, 37, 39],
                  [30, 38, 40], [30, 31, 32, 39, 41], [32, 40, 42], [32, 33, 34, 41, 43], [34, 42, 44], [34, 35, 43]]

# List with the diagonal nodes to each neighbour for each node
# 100 means there is no diagonal node
diagonals = [[2, 18, 20], [100, 3, 19], [0, 4, 18, 20, 22], [1, 5, 21], [2, 6, 20, 22, 24], [3, 7, 23],
             [4, 8, 22, 24, 26], [5, 100, 25], [6, 24, 26], [100, 11, 27], [100, 100, 100, 100, 12, 100, 28, 30],
             [100, 9, 13, 29], [100, 100, 100, 10, 14, 28, 30, 32], [100, 11, 15, 31],
             [100, 100, 100, 12, 16, 30, 32, 34],
             [100, 13, 17, 33], [100, 100, 100, 14, 100, 32, 34, 100], [100, 15, 35], [0, 2, 20, 36, 38],
             [1, 100, 21, 37],
             [0, 2, 4, 18, 22, 36, 38, 40], [3, 19, 23, 39], [2, 4, 6, 20, 24, 38, 40, 42], [5, 21, 25, 41],
             [4, 6, 8, 22, 26, 40, 42, 44], [7, 23, 100, 43], [6, 8, 24, 42, 44], [9, 29, 100],
             [100, 10, 12, 100, 30, 100, 100, 100], [11, 27, 31, 100], [10, 12, 14, 28, 32, 100, 100, 100],
             [13, 29, 33, 100],
             [12, 14, 16, 30, 34, 100, 100, 100], [15, 31, 35, 100], [14, 16, 100, 32, 100, 100, 100, 100],
             [17, 33, 100],
             [18, 20, 38], [19, 100, 39], [18, 20, 22, 36, 40], [21, 37, 41], [20, 22, 24, 38, 42], [23, 39, 43],
             [22, 24, 26, 40, 44], [25, 41, 100], [24, 26, 42]]


# returns all the indexes to be set to 0 on the currentBoard
def get_removing_indexes(currentBoard, neighbour_index, diagonalNodeIndex, turn):
    removingIndexes = []
    newNeighbourIndex = neighbour_index
    newDiagonalNodeIndex = diagonalNodeIndex

    while (newDiagonalNodeIndex != 100) and (currentBoard[newDiagonalNodeIndex] == turn * (-1)):
        removingIndexes.append(newDiagonalNodeIndex)
        newNodeIndex = newNeighbourIndex
        newNeighbourIndex = newDiagonalNodeIndex
        newDiagonalNodeIndex = diagonals[newNodeIndex][neighbourhoods[newNodeIndex].index(newNeighbourIndex)]

    return removingIndexes


# returns all the possible new boards after a legal jumping move was made. It also returns a list with the path of the
# moving stone for each possible new board (important for printing the move)
def get_new_boards_jumping(currentBoard, nodeIndex, turn, forbidden_indexes, actual_path):
    possibleNewBoards = []
    paths = []
    current_path = actual_path[:]
    for neighbour_index in neighbourhoods[nodeIndex]:
        # schlagen durch annaeherung
        diagonalNodeIndex = diagonals[nodeIndex][neighbourhoods[nodeIndex].index(neighbour_index)]
        if diagonalNodeIndex != 100:
            if (currentBoard[neighbour_index] == 0) and (currentBoard[diagonalNodeIndex] == turn * (-1)) \
                    and (neighbour_index not in forbidden_indexes):
                new_board = currentBoard[:]
                new_board[nodeIndex] = 0
                new_board[neighbour_index] = turn

                # get the indexes of the enemy stones to be removed
                removingIndexes = get_removing_indexes(currentBoard, neighbour_index, diagonalNodeIndex, turn)

                # set all the indexes in the new_board to 0
                for myIndex in removingIndexes:
                    new_board[myIndex] = 0
                possibleNewBoards.append(new_board)

                # add nodes to path for printing
                if len(current_path) == 0:
                    current_path = [nodeIndex, neighbour_index]
                    paths.append(current_path)
                else:
                    current_path.append(neighbour_index)
                    paths.append(current_path)

                # update the forbidden indexes (everything you already visited or that is on the same line)
                new_forbidden_indexes = forbidden_indexes[:]
                if len(new_forbidden_indexes) > 0:
                    new_forbidden_indexes = new_forbidden_indexes[:-1]
                    new_forbidden_indexes.append(neighbour_index)
                    new_forbidden_indexes.append(diagonalNodeIndex)
                else:
                    new_forbidden_indexes.append(nodeIndex)
                    new_forbidden_indexes.append(neighbour_index)
                    new_forbidden_indexes.append(diagonalNodeIndex)

                # get all boards if you go on from here
                dummy_boards, dummy_paths = get_new_boards_jumping(new_board, neighbour_index, turn,
                                                                   new_forbidden_indexes, current_path)
                current_path = actual_path[:]
                if len(dummy_boards) > 0:
                    for board in dummy_boards:
                        possibleNewBoards.append(board)
                    for p in dummy_paths:
                        paths.append(p)
        # schlagen durch abzug
        opposite_direction_index = diagonals[neighbour_index][neighbourhoods[neighbour_index].index(nodeIndex)]
        if opposite_direction_index != 100:
            if (currentBoard[neighbour_index] == 0) and (currentBoard[opposite_direction_index] == turn * (-1)) \
                    and (neighbour_index not in forbidden_indexes):
                new_board = currentBoard[:]
                new_board[nodeIndex] = 0
                new_board[neighbour_index] = turn

                # get the indexes of the enemy stones to be removed
                removingIndexes = get_removing_indexes(currentBoard, nodeIndex, opposite_direction_index, turn)

                # set all the indexes in the new_board to 0
                for myIndex in removingIndexes:
                    new_board[myIndex] = 0
                possibleNewBoards.append(new_board)

                # add nodes to path for printing
                if len(current_path) == 0:
                    current_path = [nodeIndex, neighbour_index]
                    paths.append(current_path)
                else:
                    current_path.append(neighbour_index)
                    paths.append(current_path)

                # update the forbidden indexes
                new_forbidden_indexes = forbidden_indexes[:]
                if len(new_forbidden_indexes) > 0:
                    new_forbidden_indexes = new_forbidden_indexes[:-1]
                    new_forbidden_indexes.append(neighbour_index)
                    new_forbidden_indexes.append(diagonalNodeIndex)
                else:
                    new_forbidden_indexes.append(nodeIndex)
                    new_forbidden_indexes.append(neighbour_index)
                    new_forbidden_indexes.append(diagonalNodeIndex)

                # get all boards if you go from here
                dummy_boards, dummy_paths = get_new_boards_jumping(new_board, neighbour_index, turn,
                                                                   new_forbidden_indexes, current_path)
                current_path = actual_path[:]
                if len(dummy_boards) > 0:
                    for board in dummy_boards:
                        possibleNewBoards.append(board)
                    for p in dummy_paths:
                        paths.append(p)

    return possibleNewBoards, paths


# returns all the boards for a normal move (if no jumping move is possible) from that nodeIndex
def get_new_boards_normal(currentBoard, nodeIndex, turn):
    possible_boards = []
    paths = []
    for neighbourIndex in neighbourhoods[nodeIndex]:
        if currentBoard[neighbourIndex] == 0:
            newBoard = currentBoard[:]
            newBoard[nodeIndex] = 0
            newBoard[neighbourIndex] = turn
            possible_boards.append(newBoard)
            paths.append([nodeIndex, neighbourIndex])
    return possible_boards, paths


# returns all the possible new boards after a legal move
def return_valid_new_boards(currentBoard, turn):
    possible_new_boards = []
    paths = []
    # check every field on the board if there is a jumping move possible
    for nodeIndex in range(len(currentBoard)):
        # check only if it's an own stone
        if currentBoard[nodeIndex] == turn:
            dummy_boards, dummy_paths = get_new_boards_jumping(currentBoard, nodeIndex, turn, [], [])
            if len(dummy_boards) > 0:
                for board in dummy_boards:
                    possible_new_boards.append(board)
                for i in dummy_paths:
                    paths.append(i)

    # if there is no jumping possible, get all the normal moves
    if len(possible_new_boards) == 0:
        for nodeIndex in range(len(currentBoard)):
            if currentBoard[nodeIndex] == turn:
                dummy_boards, dummy_paths = get_new_boards_normal(currentBoard, nodeIndex, turn)
                if len(dummy_boards) > 0:
                    for board in dummy_boards:
                        possible_new_boards.append(board)
                    for path in dummy_paths:
                        paths.append(path)
    return possible_new_boards, paths


# checks if move is legal. if so, return the new board, otherwise return currentBoard
def update_current_board(currentBoard, move, turn, isMoved, movingPieceIndex):
    legal_moves, paths = return_valid_new_boards(currentBoard, turn)
    if isMoved:
        if move[0] == movingPieceIndex:
            # legal moves must be longer than 1
            if 1 < len(move):
                dummy_board = currentBoard[:]
                dummy_board[move[0]] = 0
                dummy_board[move[1]] = turn
                if len(move) > 2:
                    for remainingMoves in move[2:]:
                        dummy_board[remainingMoves] = 0
                if dummy_board in legal_moves:
                    return dummy_board
            return currentBoard
        else:
            return currentBoard
    else:
        # legal moves must be longer than 1
        if 1 < len(move):
            dummy_board = currentBoard[:]
            dummy_board[move[0]] = 0
            dummy_board[move[1]] = turn
            if len(move) > 2:
                for remainingMoves in move[2:]:
                    dummy_board[remainingMoves] = 0
            if dummy_board in legal_moves:
                return dummy_board
        return currentBoard
