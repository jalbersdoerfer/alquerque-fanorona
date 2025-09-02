class GameFanorona:
    """ This class manages the fanorona game logic. """

    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        # at the start of the game the red player (player 1) always begins
        self.current_player = self.player1
        # board at the beginning
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1,
                              -1, 1, 0, -1, 1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        # list with the indexes of the neighbours for each node
        self.neighbourhoods = [[1, 9, 10], [0, 2, 10], [1, 3, 10, 11, 12], [2, 4, 12], [3, 5, 12, 13, 14], [4, 6, 14],
                          [5, 7, 14, 15, 16], [6, 8, 16], [7, 16, 17], [0, 10, 18], [0, 1, 2, 9, 11, 18, 19, 20],
                          [2, 10, 12, 20], [2, 3, 4, 11, 13, 20, 21, 22], [4, 12, 14, 22],
                          [4, 5, 6, 13, 15, 22, 23, 24],
                          [6, 14, 16, 24], [6, 7, 8, 15, 17, 24, 25, 26], [8, 16, 26], [9, 10, 19, 27, 28],
                          [10, 18, 20, 28],
                          [10, 11, 12, 19, 21, 28, 29, 30], [12, 20, 22, 30], [12, 13, 14, 21, 23, 30, 31, 32],
                          [14, 22, 24, 32], [14, 15, 16, 23, 25, 32, 33, 34], [16, 24, 26, 34], [16, 17, 25, 34, 35],
                          [18, 28, 36], [18, 19, 20, 27, 29, 36, 37, 38], [20, 28, 30, 38],
                          [20, 21, 22, 29, 31, 38, 39, 40],
                          [22, 30, 32, 40], [22, 23, 24, 31, 33, 40, 41, 42], [24, 32, 34, 42],
                          [24, 25, 26, 33, 35, 42, 43, 44], [26, 34, 44], [27, 28, 37], [28, 36, 38],
                          [28, 29, 30, 37, 39],
                          [30, 38, 40], [30, 31, 32, 39, 41], [32, 40, 42], [32, 33, 34, 41, 43], [34, 42, 44],
                          [34, 35, 43]]
        # List with the diagonal nodes to each neighbour for each node
        # 100 means there is no diagonal node
        self.diagonals = [[2, 18, 20], [100, 3, 19], [0, 4, 18, 20, 22], [1, 5, 21], [2, 6, 20, 22, 24], [3, 7, 23],
                     [4, 8, 22, 24, 26], [5, 100, 25], [6, 24, 26], [100, 11, 27],
                     [100, 100, 100, 100, 12, 100, 28, 30],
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
                     [18, 20, 38], [19, 100, 39], [18, 20, 22, 36, 40], [21, 37, 41], [20, 22, 24, 38, 42],
                     [23, 39, 43],
                     [22, 24, 26, 40, 44], [25, 41, 100], [24, 26, 42]]
        # Stores the fields you aren't allowed to visit
        self.forbidden_fields = []
        # Stores if there has been a move made before in this turn
        self.is_moved = False
        # Stores the piece with which we moved the move before in this turn
        self.moving_piece_index = None
        # Variable to track if the game is over
        self.game_over = False
        # Remember the winner if the game is over
        self.winner = None

    def change_current_player(self):
        """ Changes the current players turn of the game. """
        if self.current_player == self.player1:
            self.current_player = self.player2
        else:
            self.current_player = self.player1

    def get_removing_indexes(self, current_board, neighbour_index, diagonal_node_index, turn):
        """ Returns all the indexes to be set to 0 on the current_board. """
        removing_indexes = []
        new_neighbour_index = neighbour_index
        new_diagonal_node_index = diagonal_node_index
        # As long as there is still a diagonal and there is an enemy checker on this diagonal cell, add the cells
        while (new_diagonal_node_index != 100) and (current_board[new_diagonal_node_index] == turn * (-1)):
            removing_indexes.append(new_diagonal_node_index)
            new_node_index = new_neighbour_index
            new_neighbour_index = new_diagonal_node_index
            new_diagonal_node_index = self.diagonals[new_node_index][
                self.neighbourhoods[new_node_index].index(new_neighbour_index)]
        return removing_indexes

    def get_new_boards_jumping(self, current_board, node_index, turn, forbidden_indexes, actual_path, del_checkers):
        """ Returns all the possible new boards with the corresponding path after making a legal capture move with the
        node index checker. It also returns a list with the removing stones. So e.g. path = [21,22,13],
        delete_checkers = [[20,19,18], [31,40]] means move from 21 to 22 and remove 20,19 and 18 and then move from
        22 to 13 and remove 31 and 40."""
        possible_new_boards = []
        paths = []
        remove_checkers = []
        delete_checkers = del_checkers[:]
        current_path = actual_path[:]
        # Check the neighbourhood of the node index
        for neighbour_index in self.neighbourhoods[node_index]:
            ##### capture by approaching ####
            # get the corresponding diagonal node index to the neighbour index
            diagonal_node_index = self.diagonals[node_index][self.neighbourhoods[node_index].index(neighbour_index)]
            # only check cases where there is a diagonal node since nothing can be approached if there is no
            # corresponding diagonal node to the neighbour.
            if diagonal_node_index != 100:
                # if the neighbour is a free cell and the corresponding diagonal node is an enemy checker,
                # and we are allowed to move to the free neighbour cell then make the move
                if (current_board[neighbour_index] == 0) and (current_board[diagonal_node_index] == turn * (-1)) \
                        and (neighbour_index not in forbidden_indexes):
                    new_board = current_board[:]
                    new_board[node_index] = 0
                    new_board[neighbour_index] = turn
                    # get the indexes of the enemy stones to be removed
                    removing_indexes = self.get_removing_indexes(current_board, neighbour_index,
                                                                 diagonal_node_index, turn)

                    # set all the indexes in the new_board to 0
                    for my_index in removing_indexes:
                        new_board[my_index] = 0
                    possible_new_boards.append(new_board)

                    # add nodes to path for printing
                    if len(current_path) == 0:
                        current_path = [node_index, neighbour_index]
                        paths.append(current_path)
                        delete_checkers.append(removing_indexes)
                        remove_checkers.append(delete_checkers)
                    else:
                        current_path.append(neighbour_index)
                        paths.append(current_path)
                        delete_checkers.append(removing_indexes)
                        remove_checkers.append(delete_checkers)

                    # update the forbidden indexes (everything you already visited or that is on the same line)
                    new_forbidden_indexes = forbidden_indexes[:]
                    if len(new_forbidden_indexes) > 0:
                        new_forbidden_indexes = new_forbidden_indexes[:-1]
                        new_forbidden_indexes.append(neighbour_index)
                        new_forbidden_indexes.append(diagonal_node_index)
                    else:
                        new_forbidden_indexes.append(node_index)
                        new_forbidden_indexes.append(neighbour_index)
                        new_forbidden_indexes.append(diagonal_node_index)

                    # get all boards if you go on from here
                    dummy_boards, dummy_paths, dummy_removers = self.get_new_boards_jumping(new_board, neighbour_index,
                                                                                            turn,
                                                                                            new_forbidden_indexes,
                                                                                            current_path,
                                                                                            delete_checkers)
                    if len(dummy_boards) > 0:
                        for board, path, remo in zip(dummy_boards, dummy_paths, dummy_removers):
                            possible_new_boards.append(board)
                            paths.append(path)
                            remove_checkers.append(remo)


            #### capturing by moving away ####
            current_path = actual_path[:]
            delete_checkers = del_checkers[:]

            opposite_direction_index = self.diagonals[neighbour_index][
                self.neighbourhoods[neighbour_index].index(node_index)]
            if opposite_direction_index != 100:
                if (current_board[neighbour_index] == 0) and (current_board[opposite_direction_index] == turn * (-1)) \
                        and (neighbour_index not in forbidden_indexes):
                    new_board = current_board[:]
                    new_board[node_index] = 0
                    new_board[neighbour_index] = turn

                    # get the indexes of the enemy stones to be removed
                    removing_indexes = self.get_removing_indexes(current_board, node_index,
                                                                 opposite_direction_index, turn)

                    # set all the indexes in the new_board to 0
                    for my_index in removing_indexes:
                        new_board[my_index] = 0
                    possible_new_boards.append(new_board)

                    # add nodes to path for printing
                    if len(current_path) == 0:
                        current_path = [node_index, neighbour_index]
                        paths.append(current_path)
                        delete_checkers.append(removing_indexes)
                        remove_checkers.append(delete_checkers)
                    else:
                        current_path.append(neighbour_index)
                        paths.append(current_path)
                        delete_checkers.append(removing_indexes)
                        remove_checkers.append(delete_checkers)

                    # update the forbidden indexes
                    new_forbidden_indexes = forbidden_indexes[:]
                    if len(new_forbidden_indexes) > 0:
                        new_forbidden_indexes = new_forbidden_indexes[:-1]
                        new_forbidden_indexes.append(neighbour_index)
                        new_forbidden_indexes.append(diagonal_node_index)
                    else:
                        new_forbidden_indexes.append(node_index)
                        new_forbidden_indexes.append(neighbour_index)
                        new_forbidden_indexes.append(diagonal_node_index)

                        # get all boards if you go on from here
                        dummy_boards, dummy_paths, dummy_removers = self.get_new_boards_jumping(new_board,
                                                                                                neighbour_index,
                                                                                                turn,
                                                                                                new_forbidden_indexes,
                                                                                                current_path,
                                                                                                delete_checkers)
                        if len(dummy_boards) > 0:
                            for board, path, remo in zip(dummy_boards, dummy_paths, dummy_removers):
                                possible_new_boards.append(board)
                                paths.append(path)
                                remove_checkers.append(remo)

        return possible_new_boards, paths, remove_checkers

    def get_new_boards_normal(self, current_board, node_index, turn):
        """ Returns all the boards for a normal move (if no jumping move is possible) from that node_index """
        possible_boards = []
        paths = []
        removers = []
        for neighbour_index in self.neighbourhoods[node_index]:
            if current_board[neighbour_index] == 0:
                new_board = current_board[:]
                new_board[node_index] = 0
                new_board[neighbour_index] = turn
                possible_boards.append(new_board)
                paths.append([node_index, neighbour_index])
                removers.append([])
        return possible_boards, paths, removers

    def return_valid_new_boards(self, board, turn):
        """ Returns all the possible new boards from the current board state. With the corresponding path and removers
        list. """
        possible_new_boards = []
        paths = []
        removers = []
        # check every field on the board if there is a jumping move possible
        for node_index in range(len(board)):
            # check only if it's an own stone
            if board[node_index] == turn:
                dummy_boards, dummy_paths, dummy_remo = self.get_new_boards_jumping(board, node_index,
                                                                        turn, [], [],
                                                                        [])
                if len(dummy_boards) > 0:
                    for dummy_board, path, remo in zip(dummy_boards, dummy_paths, dummy_remo):
                        possible_new_boards.append(dummy_board)
                        paths.append(path)
                        removers.append(remo)
        # if there is no jumping possible, get all the normal moves
        if len(possible_new_boards) == 0:
            for node_index in range(len(board)):
                if board[node_index] == turn:
                    dummy_boards, dummy_paths , dummy_remo= self.get_new_boards_normal(board, node_index, turn)
                    if len(dummy_boards) > 0:
                        for dummy_board, path, remo in zip(dummy_boards, dummy_paths, dummy_remo):
                            possible_new_boards.append(dummy_board)
                            paths.append(path)
                            removers.append(remo)
        return possible_new_boards, paths, removers

    def is_legal_continuation(self, move):
        """ The player can't move on a field he already visited or if the field is on the same line as the
        move he just made. The fields he can't visit are in the forbidden list. If a legal continuation is made
        the method updates the board and variables and returns True. False otherwise. """

        # Get the number code for the current Player
        if self.current_player == self.player1:
            turn = 1
        else:
            turn = -1
        # if the move has just one entry or if the target field is in the forbidden fields it can't be a legal move
        if (len(move) < 2) or move[1] in self.forbidden_fields:
            return False
        else:
            legal_moves, paths, removers = self.return_valid_new_boards(self.current_board, turn)
            # Check if we already moved in this turn, if so also check if we still move with the same checker.
            if (self.is_moved and self.moving_piece_index == move[0]) or self.is_moved == False:
                dummy_board = self.current_board[:]
                dummy_board[move[0]] = 0
                dummy_board[move[1]] = turn
                # set the deleted checker cells to 0
                if len(move) > 2:
                    for remainingMoves in move[2:]:
                        dummy_board[remainingMoves] = 0
                # Check if the new board is a legal move, if so return true and set the variables
                if dummy_board in legal_moves:
                    # Update board
                    self.current_board = dummy_board
                    # Update moving_piece_index
                    self.moving_piece_index = move[1]
                    # update forbidden fields
                    if len(self.forbidden_fields) > 0:
                        self.forbidden_fields = self.forbidden_fields[:-1]
                        self.forbidden_fields.append(move[1])
                        diagonal_node_index = self.diagonals[move[0]][
                            self.neighbourhoods[move[0]].index(move[1])]
                        self.forbidden_fields.append(diagonal_node_index)
                    else:
                        self.forbidden_fields.append(move[0])
                        self.forbidden_fields.append(move[1])
                        diagonal_node_index = self.diagonals[move[0]][
                            self.neighbourhoods[move[0]].index(move[1])]
                        self.forbidden_fields.append(diagonal_node_index)
                    # Update is_moved
                    self.is_moved = True
                    # Check if game is over
                    # check if the game is over. If so set the game_over variable to true
                    if not ((1 in self.current_board) and (-1 in self.current_board)):
                        self.game_over = True
                        if sum(self.current_board) > 0:
                            self.winner = self.player1
                        else:
                            self.winner = self.player2
                    return True
                else:
                    return False
            else:
                return False