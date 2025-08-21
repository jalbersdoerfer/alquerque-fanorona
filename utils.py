import pygame

def draw_board(screen, board_coordinates, game):
    """ Draws the current board. """
    for i in range(len(board_coordinates)):
        if game.current_board[i] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates[i], 60)
        elif game.current_board[i] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates[i], 60)

def draw_player_rectangle(screen, player1, player1_text, player2_text, game, offset):
    """ Draws the green rectangle around the current player. """
    if game.current_player == player1:
        pygame.draw.rect(screen, 'green', player1_text.get_rect(topleft=(offset, 1000)), 3)
    else:
        pygame.draw.rect(screen, 'green', player2_text.get_rect(topleft=(offset, 150)), 3)

def check_if_any_cell_is_pressed(board_recs):
    """ Checks if a cell was pressed and returns the index of this cell. If no cell is pressed return -1"""

    for cellID in range(len(board_recs)):
        if board_recs[cellID].collidepoint(pygame.mouse.get_pos()):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                return cellID
        # if no rectangle is pressed return -1
    return -1

def draw_move_path(screen, move_path, board_coordinates):
    for move in move_path:
        pygame.draw.circle(screen, 'green', board_coordinates[move], 60, 5)