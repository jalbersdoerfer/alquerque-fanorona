import random
import ai

class Player:
    """ This class represents the player of the game. Can be human or AI"""

    def __init__(self, player_type, player_name):
        self.player_type = player_type
        self.player_name = player_name

    def get_ai_move_alq(self, game, turn):
        """ Returns the AI move for the alquerque game depending on the current game state and the chosen AI."""
        # Get move for Random-AI
        if self.player_type == 'Random-AI':
            legal_moves, paths = game.return_valid_new_boards(game.current_board, turn)
            move_index = random.choice(range(len(legal_moves)))
            return paths[move_index]
        # Get move for MCTS-AI
        if self.player_type == 'MCTS-AI':
            new_board, move = ai.get_ai_move_mc_tree_search(game, turn, 100, 'alq')
            return move
        else:
            return None

    def get_ai_move_fan(self, game, turn):
        """ Returns the AI move for the fanorona game depending on the current game state and the chosen AI."""
        # Get move for Random-AI
        if self.player_type == 'Random-AI':
            legal_moves, paths, removers = game.return_valid_new_boards(game.current_board, turn)
            move_index = random.choice(range(len(legal_moves)))
            return legal_moves[move_index], paths[move_index], removers[move_index]
        # Get move for MCTS-AI
        if self.player_type == 'MCTS-AI':
            new_board, move, removers = ai.get_ai_move_mc_tree_search(game, turn, 100, 'fan')
            return new_board, move, removers
        else:
            return None
