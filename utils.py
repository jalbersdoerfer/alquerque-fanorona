import pygame

def draw_board(screen, board_coordinates, game):
    for i in range(len(board_coordinates)):
        if game.current_board[i] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates[i], 60)
        elif game.current_board[i] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates[i], 60)

def draw_player_rectangle(screen, player1, player1_text, player2_text, game, offset):
    if game.current_player == player1:
        pygame.draw.rect(screen, 'green', player1_text.get_rect(topleft=(offset, 1000)), 3)
    else:
        pygame.draw.rect(screen, 'green', player2_text.get_rect(topleft=(offset, 150)), 3)