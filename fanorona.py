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