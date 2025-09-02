from Utilities import utils


class GameAlquerque:
    """ This class manages the alquerque game logic. """

    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        # at the start of the game the red player (player 1) always begins
        self.current_player = self.player1
        # board at the beginning
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        self.current_move = None
        self.game_over = False
        self.winner = None
        # List with the indexes of the neighbours for each node
        self.neighbourhoods = [[1, 5, 6], [0, 2, 6], [1, 3, 6, 7, 8], [2, 4, 8], [3, 8, 9], [0, 6, 10],
                               [0, 1, 2, 5, 7, 10, 11, 12], [2, 6, 8, 12], [2, 3, 4, 7, 9, 12, 13, 14],
                               [4, 8, 14], [5, 6, 11, 15, 16], [6, 10, 12, 16], [6, 7, 8, 11, 13, 16, 17, 18],
                               [8, 12, 14, 18], [8, 9, 13, 18, 19], [10, 16, 20], [10, 11, 12, 15, 17, 20, 21, 22],
                               [12, 16, 18, 22], [12, 13, 14, 17, 19, 22, 23, 24], [14, 18, 24], [15, 16, 21],
                               [16, 20, 22], [16, 17, 18, 21, 23], [18, 22, 24], [18, 19, 23]]
        # list with the diagonal nodes to each neighbour for each node (100 means there is no diagonal node)
        self.diagonals = [[2, 10, 12], [100, 3, 11], [0, 4, 10, 12, 14], [1, 100, 13], [2, 12, 14], [100, 7, 15],
             [100, 100, 100, 100, 8, 100, 16, 18],
             [100, 5, 9, 17], [100, 100, 100, 6, 100, 16, 18, 100], [100, 7, 19], [0, 2, 12, 20, 22], [1, 100, 13, 21],
             [0, 2, 4, 10, 14, 20, 22, 24], [3, 11, 100, 23], [2, 4, 12, 22, 24], [5, 17, 100],
             [100, 6, 8, 100, 18, 100, 100, 100],
             [7, 15, 19, 100], [6, 8, 100, 16, 100, 100, 100, 100], [9, 17, 100], [10, 12, 22], [11, 100, 23],
             [10, 12, 14, 20, 24],
             [13, 21, 100], [12, 14, 22]]

    def change_current_player(self):
        """ Changes the current players turn of the game. """
        if self.current_player == self.player1:
            self.current_player = self.player2
        else:
            self.current_player = self.player1

    def get_new_boards_jumping(self, current_board, node_index, turn, actual_path):
        """ Gets all the jumping moves that are possible and returns the resulting boards and the paths that lead to
        the new boards (for printing the AI-move). """
        possible_new_boards = []
        paths = []
        current_path = actual_path[:]
        for neighbour_index in self.neighbourhoods[node_index]:
            if current_board[neighbour_index] == turn * (-1):
                diagonal_node_index = self.diagonals[node_index][self.neighbourhoods[node_index].index(neighbour_index)]
                if diagonal_node_index != 100:
                    if current_board[diagonal_node_index] == 0:
                        new_board = current_board[:]
                        new_board[node_index] = 0
                        new_board[neighbour_index] = 0
                        new_board[diagonal_node_index] = turn
                        possible_new_boards.append(new_board)
                        # append the new node to the path for printing the path
                        if len(current_path) == 0:
                            current_path = [node_index, neighbour_index, diagonal_node_index]
                            paths.append(current_path)
                        else:
                            current_path.append(neighbour_index)
                            current_path.append(diagonal_node_index)
                            paths.append(current_path)
                        # unpack list again
                        dummy_boards, dummy_paths = self.get_new_boards_jumping(new_board, diagonal_node_index, turn,
                                                                           current_path)
                        current_path = actual_path[:]
                        for i in dummy_boards:
                            possible_new_boards.append(i)
                        for i in dummy_paths:
                            paths.append(i)
        return possible_new_boards, paths

    def return_valid_new_boards(self, current_board, turn):
        """ Checks if there are any jumping moves possible, if not than get all the normal moves."""
        possible_new_boards = []
        paths = []
        # checks if there are any jumping moves possible
        for node_index in range(25):
            if current_board[node_index] == turn:
                dummy_boards, dummy_paths = self.get_new_boards_jumping(current_board, node_index, turn, [])
                if len(dummy_boards) > 0:
                    for i in dummy_boards:
                        possible_new_boards.append(i)
                    for i in dummy_paths:
                        paths.append(i)
        # filter out all the single jumping moves if there is a multiple jumping move possible
        if len(possible_new_boards) != 0:
            for move in possible_new_boards:
                changes = utils.get_changes_in_list(current_board, move, turn)
                if changes >= 2:
                    possible_new_boards, paths = utils.filter_possible_boards(current_board, possible_new_boards, turn, paths)
                    return possible_new_boards, paths

        # gets all the normal moves if no jumping moves are possible
        if len(possible_new_boards) == 0:
            for node_index in range(25):
                if current_board[node_index] == turn:
                    for neighbour_index in self.neighbourhoods[node_index]:
                        if current_board[neighbour_index] == 0:
                            new_board = current_board[:]
                            new_board[node_index] = 0
                            new_board[neighbour_index] = turn
                            possible_new_boards.append(new_board)
                            paths.append([node_index, neighbour_index])

        if len(possible_new_boards) > 0:
            return possible_new_boards, paths
        else:
            possible_new_boards.append(current_board)
            return possible_new_boards, []

    def check_move(self, move):
        """ Checks if the move is legal. If so set the current board to the new board and check if the game is over.
        If the move is not legal return false and change nothing. """
        # Get the number code for the current Player
        if self.current_player == self.player1:
            turn = 1
        else:
            turn = -1
        # get all the legal_moves (possible new boards) and legal move_paths leading to that boards
        legal_moves , paths = self.return_valid_new_boards(self.current_board, turn)
        dummy_board = self.current_board[:]
        # check if jumping move was made
        if len(move) == 2:
            dummy_board[move[0]] = 0
            dummy_board[move[1]] = turn
            if dummy_board in legal_moves:
                self.current_board = dummy_board
                # check if the game is over. If so set the game_over variable to true
                if not ((1 in self.current_board) and (-1 in self.current_board)):
                    self.game_over = True
                    if sum(self.current_board) > 0:
                        self.winner = self.player1
                    else:
                        self.winner = self.player2
                return True
        # Check if there is an illegal path clicked, but it results in a legal move
        if (len(move) > 2) and (utils.no_consecutive_jumping(move, turn, self.current_board)):
            return False
        # Check if normal move was made
        dummy_board = self.current_board[:]
        for i in range(len(move)):
            if i < len(move) - 1:
                dummy_board[move[i]] = 0
            else:
                dummy_board[move[i]] = turn
        if dummy_board in legal_moves:
            self.current_board = dummy_board
            # check if the game is over. If so set the game_over variable to true
            if not ((1 in self.current_board) and (-1 in self.current_board)):
                self.game_over = True
                if sum(self.current_board) > 0:
                    self.winner = self.player1
                else:
                    self.winner = self.player2
            return True

        return False