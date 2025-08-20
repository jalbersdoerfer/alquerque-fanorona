import asyncio
import pygame

from oldCode import alquerqueView as alqView, fanoronaView as fanView
from sys import exit


def print_help_box(screen, help_surface):
    help_rect = help_surface.get_rect(center=(2200, 100))
    pygame.draw.rect(screen, 'blue', (2000, 50, 400, 100), 2)
    screen.blit(help_surface, help_rect)


def run_starting_window(screen, text_surface_alquerque, alquerque_rect, text_surface_fanorona, fanorona_rect):
    screen.fill('grey')
    # alquerque button
    pygame.draw.rect(screen, 'azure3', alquerque_rect)
    pygame.draw.rect(screen, 'blue', alquerque_rect, 1)
    screen.blit(text_surface_alquerque, alquerque_rect)
    # fanorona button
    pygame.draw.rect(screen, 'azure3', fanorona_rect)
    pygame.draw.rect(screen, 'blue', fanorona_rect, 1)
    screen.blit(text_surface_fanorona, fanorona_rect)

    mouse_pos = pygame.mouse.get_pos()

    # check if one of the buttons was clicked
    if alquerque_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alqView.starting_window = False
            alqView.alquerque_choosing_window = True

    if fanorona_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alqView.starting_window = False
            fanView.fanorona_choosing_window = True


# the main method. Initiates pygame, the window and everything else that is important for printing on the
# screen
async def main():
    # initiate pygame
    pygame.init()

    # create a clock
    clock = pygame.time.Clock()

    # The starting window is initialized here
    screen = pygame.display.set_mode((2500, 1200))
    screen.fill('grey')
    pygame.display.set_caption('Alquerque/Fanorona')

    # font for texts etc.
    my_font = pygame.font.Font(None, 80)
    help_font = pygame.font.Font(None, 50)

    # Regular Surfaces
    board_surface_alquerque = pygame.image.load('../pictures/AlquerqueBoard.png').convert_alpha()
    board_surface_fanorona = pygame.image.load('../pictures/FanoronaBoard.png').convert_alpha()
    text_surface_NewGame = my_font.render('New Game', True, 'Black')
    newGame_rect_alq = text_surface_NewGame.get_rect(topleft=(1200, 700))
    newGame_rect_fan = text_surface_NewGame.get_rect(topleft=(2100, 700))
    text_surface_Player1 = my_font.render('Player 1', True, 'Black')
    player1_rect_alq = text_surface_Player1.get_rect(topleft=(1200, 1000))
    player1_rect_fan = text_surface_Player1.get_rect(topleft=(2010, 1000))
    text_surface_Player2 = my_font.render('Player 2', True, 'Black')
    player2_rect_alq = text_surface_Player2.get_rect(topleft=(1200, 150))
    player2_rect_fan = text_surface_Player2.get_rect(topleft=(2010, 150))
    text_surface_move = my_font.render('Move', True, 'Black')
    move_rect_alq = text_surface_move.get_rect(topleft=(1200, 500))
    move_rect_fan = text_surface_move.get_rect(topleft=(2100, 500))
    text_surface_alquerque = my_font.render('Alquerque', True, 'Black')
    alquerque_rect = text_surface_alquerque.get_rect(center=(1000, 300))
    text_surface_fanorona = my_font.render('Fanorona', True, 'Black')
    fanorona_rect = text_surface_fanorona.get_rect(center=(1500, 300))
    text_surface_1v1 = my_font.render('1v1', True, 'Black')
    rect_1v1 = text_surface_1v1.get_rect(center=(1000, 600))
    text_surface_comp_random = my_font.render('Random', True, 'Black')
    rect_comp_random = text_surface_comp_random.get_rect(center=(1500, 600))
    text_surface_comp_mcts = my_font.render('MCTS', True, 'Black')
    rect_comp_mcts = text_surface_comp_mcts.get_rect(center=(1500, 700))
    text_surface_human = my_font.render('Human', True, 'blue')
    text_surface_Done = my_font.render('Done', True, 'Black')
    done_rect = text_surface_Done.get_rect(topleft=(2100, 600))
    text_surface_backButton = my_font.render('Back', True, 'Black')
    text_surface_help1 = help_font.render('Choose your game!', True, 'Black')
    text_surface_help_fano = my_font.render('Help', True, 'Black')

    # Everything will be drawn here and the screen will be updated here
    while True:
        if alqView.starting_window:
            run_starting_window(screen, text_surface_alquerque, alquerque_rect, text_surface_fanorona, fanorona_rect)
            print_help_box(screen, text_surface_help1)

        # ALQUERQUE WINDOWS
        elif alqView.alquerque_choosing_window:
            alqView.run_alquerque_choosing(screen, text_surface_1v1, rect_1v1, text_surface_comp_random,
                                           rect_comp_random, text_surface_comp_mcts, rect_comp_mcts,
                                           text_surface_backButton)

        elif alqView.alquerque_window_1v1:
            alqView.run_alquerque_1v1(screen, board_surface_alquerque, text_surface_NewGame, text_surface_Player1,
                                      text_surface_Player2, text_surface_move, player1_rect_alq, player2_rect_alq,
                                      newGame_rect_alq, move_rect_alq, text_surface_human, text_surface_backButton)

        elif alqView.alquerque_window_choose_comp:
            alqView.run_alquerque_choosing_comp(screen, text_surface_Player1, text_surface_Player2,
                                                text_surface_backButton)

        # Player chose player1
        elif alqView.alquerque_comp_1:
            if alqView.alquerque_ai == 0:
                text_surface_comp = text_surface_comp_random
            else:
                text_surface_comp = text_surface_comp_mcts
            player = 1
            alqView.run_alquerque_comp(screen, board_surface_alquerque, text_surface_NewGame, text_surface_Player1,
                                       text_surface_Player2, text_surface_comp, text_surface_move,
                                       player1_rect_alq, player2_rect_alq, newGame_rect_alq, move_rect_alq, player,
                                       text_surface_human, text_surface_backButton)

        elif alqView.alquerque_comp_2:
            if alqView.alquerque_ai == 0:
                text_surface_comp = text_surface_comp_random
            else:
                text_surface_comp = text_surface_comp_mcts
            player = -1
            alqView.run_alquerque_comp(screen, board_surface_alquerque, text_surface_NewGame, text_surface_Player1,
                                       text_surface_Player2, text_surface_comp, text_surface_move,
                                       player1_rect_alq, player2_rect_alq, newGame_rect_alq, move_rect_alq, player,
                                       text_surface_human, text_surface_backButton)

        # FANORONA WINDOWS
        elif fanView.fanorona_choosing_window:
            fanView.run_fanorona_choosing(screen, text_surface_1v1, rect_1v1, text_surface_comp_random,
                                          rect_comp_random, text_surface_comp_mcts, rect_comp_mcts,
                                          text_surface_backButton)

        elif fanView.fanorona_window_1v1:
            fanView.run_fanorona_1v1(screen, board_surface_fanorona, text_surface_NewGame, text_surface_Player1,
                                     text_surface_Player2, text_surface_move, player1_rect_fan, player2_rect_fan,
                                     newGame_rect_fan, move_rect_fan, text_surface_human, text_surface_Done, done_rect,
                                     text_surface_backButton, text_surface_help_fano)

        elif fanView.fanorona_window_choose_comp:
            fanView.run_fanorona_choosing_comp(screen, text_surface_Player1, text_surface_Player2,
                                               text_surface_backButton)

        # Player chose player1
        elif fanView.fanorona_comp_1:
            if fanView.fanorona_ai == 0:
                text_surface_comp = text_surface_comp_random
            else:
                text_surface_comp = text_surface_comp_mcts
            player = 1
            fanView.run_fanorona_comp(screen, board_surface_fanorona, text_surface_NewGame, text_surface_Player1,
                                      text_surface_Player2, text_surface_comp, text_surface_move,
                                      player1_rect_fan, player2_rect_fan, newGame_rect_fan, move_rect_fan, player,
                                      text_surface_human, text_surface_Done, done_rect, text_surface_backButton,
                                      text_surface_help_fano)

        elif fanView.fanorona_comp_2:
            if fanView.fanorona_ai == 0:
                text_surface_comp = text_surface_comp_random
            else:
                text_surface_comp = text_surface_comp_mcts
            player = -1
            fanView.run_fanorona_comp(screen, board_surface_fanorona, text_surface_NewGame, text_surface_Player1,
                                      text_surface_Player2, text_surface_comp, text_surface_move,
                                      player1_rect_fan, player2_rect_fan, newGame_rect_fan, move_rect_fan, player,
                                      text_surface_human, text_surface_Done, done_rect, text_surface_backButton,
                                      text_surface_help_fano)

        # checks if one of all the possible inputs is happening right now
        for event in pygame.event.get():
            # Closes game if player closed it
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        # Updates the whole window
        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)


asyncio.run(main())

