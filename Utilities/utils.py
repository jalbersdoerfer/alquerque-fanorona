import pygame

def draw_board(screen, board_coordinates, game):
    """ Draws the current board. """
    for i in range(len(board_coordinates)):
        if game.current_board[i] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates[i], 60)
        elif game.current_board[i] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates[i], 60)

def draw_player_rectangle(screen, player1_text, player2_text, game, offset):
    """ Draws the green rectangle around the current player. """
    if game.current_player.player_name == "Player1":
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
    """ Draws the yellow circles to mark the players move. """
    for move in move_path:
        pygame.draw.circle(screen, 'green', board_coordinates[move], 60, 5)

def draw_game_over_rec(screen, winner, identifier):
    """ Draws the game over rectangle. """
    font = pygame.font.Font(None, 60)
    text_surface = font.render(f'{winner} won!', True, 'black')
    if identifier == 'alq':
        text_rect = text_surface.get_rect(center=(600,600))
    else:
        text_rect = text_surface.get_rect(center=(1005, 600))
    box_rect = text_rect.inflate(20,20)
    pygame.draw.rect(screen, 'white', box_rect)
    pygame.draw.rect(screen, 'black', box_rect, 3)
    screen.blit(text_surface, text_rect)

def draw_illegal_move_rec(screen, identifier):
    """ Draws the illegal move rectangle. """
    font = pygame.font.Font(None, 80)
    text_surface = font.render("Illegal Move!!", True, 'red')
    if identifier == 'alq':
        text_rect = text_surface.get_rect(center=(1300,900))
    else:
        text_rect = text_surface.get_rect(center=(2200, 950))
    pygame.draw.rect(screen, 'green', text_rect)
    screen.blit(text_surface, text_rect)

def interpolate_point(start_pos, end_pos, factor):
    """ Returns the coordinates of the line between start and endpoint if you moved for example factor=0.45 so 45%
    of the way. """
    x1, y1 = start_pos
    x2, y2 = end_pos
    x = x1 + factor * (x2 - x1)
    y = y1 + factor * (y2 - y1)
    return x, y

def draw_animation_board_fan(screen, view_board, board_coordinates, move_path, animation_progress, removers):
    """ Draw the current fanorona board during the animation."""
    dummy_board = view_board.copy()
    players_turn = view_board[move_path[0]]
    phases = [i+1 for i in range(len(move_path)-1)]
    moving_checker_position = board_coordinates[move_path[-1]]
    # Iterate over the different phases of the moving path. e.g. move = [5,6,7] than the first phase is moving from
    # 5 to 6 and the second phase is to move from 6 to 7. Determine in which phase you are and calculate the
    # moving checker position
    for phase in phases:
        # set the cells we already visited to 0 since there are no checkers anymore
        for i in range(phase):
            dummy_board[move_path[i]] = 0
        if phase >1:
            # set the removers we already removed to 0
            for checker in removers[phase - 2]:
                dummy_board[checker] = 0
        # if the animation process is at the current node draw the checker at the current node
        if animation_progress == phase:
            moving_checker_position = board_coordinates[move_path[phase]]
            # set the removed checkers in this phase to 0
            for checker in removers[phase - 1]:
                dummy_board[checker] = 0
            break
        elif animation_progress < phase:
            # get the coordinates of the start end endpoint of the line the checker is currently moving
            # and how long it already traveled (factor)
            start_pos = board_coordinates[move_path[phase-1]]
            target_pos = board_coordinates[move_path[phase]]
            factor = animation_progress - int(animation_progress)
            # get the coordinates of the moving checker
            x, y = interpolate_point(start_pos, target_pos, factor)
            moving_checker_position = (x,y)
            # break out of the loop since we don't want to check later phases
            break

    # draw the current board
    for i in range(len(board_coordinates)):
        if dummy_board[i] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates[i], 60)
        elif dummy_board[i] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates[i], 60)
    # draw the moving checker
    if players_turn == -1:
        pygame.draw.circle(screen, 'black', moving_checker_position, 60)
    else:
        pygame.draw.circle(screen, 'brown', moving_checker_position, 60)

def draw_animation_board_alq(screen, view_board, board_coordinates, move_path, animation_progress):
    """ Draw the current alquerque board during the animation."""
    dummy_board = view_board.copy()
    players_turn = view_board[move_path[0]]
    phases = [i+1 for i in range(len(move_path)-1)]
    moving_checker_position = board_coordinates[move_path[-1]]
    # Iterate over the different phases of the moving path. e.g. move = [5,6,7] than the first phase is moving from
    # 5 to 6 and the second phase is to move from 6 to 7. Determine in which phase you are and calculate the
    # moving checker position
    for phase in phases:
        # set the cells we already visited to 0 since there are no checkers anymore
        for i in range(phase):
            dummy_board[move_path[i]] = 0
        # if the animation process is at the current node draw the checker at the current node
        if animation_progress == phase:
            moving_checker_position = board_coordinates[move_path[phase]]
            break
        elif animation_progress < phase:
            # get the coordinates of the start end endpoint of the line the checker is currently moving
            # and how long it already traveled (factor)
            start_pos = board_coordinates[move_path[phase-1]]
            target_pos = board_coordinates[move_path[phase]]
            factor = animation_progress - int(animation_progress)
            # get the coordinates of the moving checker
            x, y = interpolate_point(start_pos, target_pos, factor)
            moving_checker_position = (x,y)
            # break out of the loop since we don't want to check later phases
            break

    # draw the current board
    for i in range(len(board_coordinates)):
        if dummy_board[i] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates[i], 60)
        elif dummy_board[i] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates[i], 60)
    # draw the moving checker
    if players_turn == -1:
        pygame.draw.circle(screen, 'black', moving_checker_position, 60)
    else:
        pygame.draw.circle(screen, 'brown', moving_checker_position, 60)

def no_consecutive_jumping(move, turn, current_board):
    """ Checks if every odd number is an opponents stone. """
    for i in range(len(move)):
        # if number i is odd
        if (i % 2) != 0:
            # if there is no opponents stone
            if current_board[move[i]] != turn * (-1):
                return True
    return False

def get_changes_in_list(current_board, move, turn):
    """ Returns the number of enemy stones that were taken away. """
    opponent_stones_before = current_board.count(turn * (-1))
    opponent_stones_after = move.count(turn * (-1))
    changes = opponent_stones_before - opponent_stones_after
    return changes

def filter_possible_boards(current_board, possible_new_boards, turn, paths):
    """ Filters out every move from possible_new_boards that is not a multiple move"""
    dummy_boards = []
    dummy_paths = []
    for i in range(len(possible_new_boards)):
        if get_changes_in_list(current_board, possible_new_boards[i], turn) >= 2:
            dummy_boards.append(possible_new_boards[i])
            dummy_paths.append(paths[i])
    return dummy_boards, dummy_paths
