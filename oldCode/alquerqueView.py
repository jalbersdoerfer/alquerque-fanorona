import pygame
from oldCode import ai, alquerque as alq

board_coordinates_alquerque = [(150, 150), (370, 150), (600, 150), (825, 150), (1050, 150),
                               (150, 370), (370, 370), (600, 370), (825, 370), (1050, 370),
                               (150, 600), (370, 600), (600, 600), (825, 600), (1050, 600),
                               (150, 830), (370, 830), (600, 830), (825, 830), (1050, 830),
                               (150, 1060), (370, 1060), (600, 1060), (825, 1060), (1050, 1060)]

# window variables to check which window to show
alquerque_window_1v1 = False
alquerque_choosing_window = False
alquerque_window_choose_comp = False
alquerque_comp_1 = False
alquerque_comp_2 = False
starting_window = True

# the starting alquerque board (1 is red and always player 1, 0 is an empty field and -1 a black field)
current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]

# variable to know who has to move
turn = 1  # player1 is always 1 (Red)

gameOver = False

# list for saving the user input (the fields he clicked on)
move = []

# the list of fields the AI moved (important for printing the path of the AI-move)
path = []

# the list of stones that the AI removed (important for printing)
changes = []

illegal_move = False

# the ai variable is 0 for the random ai and 1 for the mcts
alquerque_ai = 0

# locks the user input if the animation of the AI-move is still running
animationRunning = False

# saves the board before the AI-move (for printing the AI-move)
oldBoard = []

# list with the coordinates for the AI-move (for printing the actual move)
coordinateList = []

# running variable to iterate through coordinateList (printing the AI-move)
positionalIndex = 0

# create rectangles at board coordinates
transparent_board_field_surface = pygame.Surface((100, 100))
transparent_board_field_surface.fill('red')
board_rectangles = []
for i in board_coordinates_alquerque:
    rect = transparent_board_field_surface.get_rect(center=i)
    board_rectangles.append(rect)


# resets all the changed global variables for a new game
def reset_global_variables():
    global current_board
    global turn
    global gameOver
    global move
    global illegal_move
    global path
    global changes
    global animationRunning
    global oldBoard
    global coordinateList
    global positionalIndex

    current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    turn = 1
    gameOver = False
    move = []
    illegal_move = False
    path = []
    changes = []
    animationRunning = False
    oldBoard = []
    coordinateList = []
    positionalIndex = 0


# checks all the rectangles if one is pressed, if so return the id of the rectangle
def check_if_board_rectangle_is_Pressed():
    for recID in range(len(board_rectangles)):
        if board_rectangles[recID].collidepoint(pygame.mouse.get_pos()):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                return recID
    # no rectangle pressed
    return -1


# draws a given board on the screen
def drawBoard(screen, board):
    for myIndex in range(len(board_coordinates_alquerque)):
        if board[myIndex] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates_alquerque[myIndex], 60)
        elif board[myIndex] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates_alquerque[myIndex], 60)


# draws the board without the stone that moves over the board (path[0]) and then the stone each time at
# a new position
def animateAiMove(screen):
    global animationRunning
    global positionalIndex
    global oldBoard
    global path
    global coordinateList
    global turn
    # set the starting node to 0 and print the modified board
    modifiedBoard = oldBoard[:]
    modifiedBoard[path[0]] = 0

    if positionalIndex < len(coordinateList):
        drawBoard(screen, modifiedBoard)
        if turn == -1:
            pygame.draw.circle(screen, 'brown', coordinateList[positionalIndex], 60)
        else:
            pygame.draw.circle(screen, 'black', coordinateList[positionalIndex], 60)
        positionalIndex = positionalIndex + 1
    else:
        positionalIndex = 0
        coordinateList = []
        animationRunning = False


# creates the list of coordinates the moving stone from the AI-move has to be printed
# from one node to the next print the stone at 100 different coordinates
def getCoordinateList():
    global path
    dummyCoordinateList = []
    for myIndex in range(len(path)):
        # check if we didn't reach the last node
        if myIndex < len(path) - 1:
            coordinate1 = board_coordinates_alquerque[path[myIndex]]
            coordinate2 = board_coordinates_alquerque[path[myIndex + 1]]
            for x in range(50):
                newX = x * ((coordinate2[0] - coordinate1[0]) / 50) + coordinate1[0]
                newY = x * ((coordinate2[1] - coordinate1[1]) / 50) + coordinate1[1]
                dummyCoordinateList.append((newX, newY))
    return dummyCoordinateList


def draw_help_box(screen):
    # help box
    myFont = pygame.font.Font(None, 25)
    helpText1 = myFont.render('Rules:', True, 'red')
    helpText2 = myFont.render('-> Red begins', True, 'black')
    helpText3 = myFont.render('-> You have to move every round', True, 'black')
    helpText4 = myFont.render('-> You can only move along a black line to the next free node', True, 'black')
    helpText5 = myFont.render('-> You can capture a piece by moving straight over it to the free node behind ',
                              True, 'black')
    helpText6 = myFont.render('-> You have to capture a piece if possible', True, 'black')
    helpText7 = myFont.render('   (you have to capture multiple enemy pieces with one stone if possible)', True,
                              'black')
    helpText8 = myFont.render('-> You win if you capture all the enemy pieces', True, 'black')
    helpText9 = myFont.render('How to play:', True, 'red')
    helpText10 = myFont.render('1. Click on the piece you want to move', True, 'black')
    helpText11 = myFont.render('2. Click on every field along your path', True, 'black')
    helpText12 = myFont.render('3. Click the move button to execute the move', True, 'black')

    screen.blit(helpText1, (1800, 50))
    screen.blit(helpText2, (1800, 100))
    screen.blit(helpText3, (1800, 150))
    screen.blit(helpText4, (1800, 200))
    screen.blit(helpText5, (1800, 250))
    screen.blit(helpText6, (1800, 300))
    screen.blit(helpText7, (1800, 350))
    screen.blit(helpText8, (1800, 400))
    screen.blit(helpText9, (1800, 450))
    screen.blit(helpText10, (1800, 500))
    screen.blit(helpText11, (1800, 550))
    screen.blit(helpText12, (1800, 600))
    pygame.draw.rect(screen, 'blue', (1780, 30, 660, 600), 2)


# draws everything that doesn't move (background and buttons)
def draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, actual_player_1, actual_player_2, text_surface_backButton):
    global illegal_move

    rect_backButton = text_surface_backButton.get_rect(topleft=(2000, 1000))

    # actually drawing the stuff to the surface
    screen.fill('grey')
    screen.blit(board_surface, (105, 105))
    # newgame button
    newgame_rect = text_surface_NewGame.get_rect(topleft=(1200, 700))
    pygame.draw.rect(screen, 'azure3', newgame_rect)
    pygame.draw.rect(screen, 'blue', newgame_rect, 1)
    screen.blit(text_surface_NewGame, (1200, 700))
    # move button
    move_rect = text_surface_move.get_rect(topleft=(1200, 500))
    pygame.draw.rect(screen, 'azure3', move_rect)
    pygame.draw.rect(screen, 'blue', move_rect, 1)
    screen.blit(text_surface_move, (1200, 500))

    screen.blit(text_surface_Player1, (1200, 1000))
    screen.blit(text_surface_Player2, (1200, 150))
    screen.blit(actual_player_1, (1500, 1000))
    screen.blit(actual_player_2, (1500, 150))

    # back button
    pygame.draw.rect(screen, 'azure3', rect_backButton)
    pygame.draw.rect(screen, 'blue', rect_backButton, 1)
    screen.blit(text_surface_backButton, rect_backButton)

    draw_help_box(screen)

    if illegal_move:
        print_illegal_move(screen)


# returns true if either 1 or -1 is not in the list
def check_if_game_over(currentBoard):
    if (1 in currentBoard) and (-1 in currentBoard):
        return False
    else:
        return True


# prints that you made an illegal move
def print_illegal_move(screen):
    my_font = pygame.font.Font(None, 80)
    ill_surface = my_font.render('Illegal Move!!', True, 'blue')
    ill_rect = ill_surface.get_rect(center=(1300, 800))
    pygame.draw.rect(screen, 'green', ill_rect)
    screen.blit(ill_surface, ill_rect)


# prints the you won window if the turn won
def print_game_over(screen, playerTurn):
    my_font = pygame.font.Font(None, 80)
    if playerTurn == 1:
        win_surface = my_font.render('Player 1 won', True, 'blue')
    else:
        win_surface = my_font.render('Player 2 won', True, 'blue')
    text_rect = win_surface.get_rect(center=(600, 600))
    pygame.draw.rect(screen, 'green', text_rect)
    screen.blit(win_surface, text_rect)


def already_pressed(recID, myMove):
    if recID in myMove:
        return True
    else:
        return False


# draws the green circles around the fields the user clicked on
def draw_circles(screen, myMove):
    for entrie in myMove:
        pygame.draw.circle(screen, 'green', board_coordinates_alquerque[entrie], 60, 5)


# draws the green rectangle around the player whos turn it is
def drawPlayerRectangle(screen, player1_rect, player2_rect):
    global turn
    if turn == 1:
        pygame.draw.rect(screen, 'green', player1_rect, 5)
    else:
        pygame.draw.rect(screen, 'green', player2_rect, 5)


# runs the window where the user can choose if he wants to play 1v1 or vs the computer
def run_alquerque_choosing(screen, text_surface_1v1, rect_1v1, text_surface_comp_random, rect_comp_random,
                           text_surface_comp_mcts, rect_comp_mcts, text_surface_backButton):
    global alquerque_window_1v1
    global alquerque_choosing_window
    global alquerque_window_choose_comp
    global alquerque_ai
    global starting_window

    rect_backButton = text_surface_backButton.get_rect(topleft=(1200, 1000))

    screen.fill('grey')
    # 1v1 button
    pygame.draw.rect(screen, 'azure3', rect_1v1)
    pygame.draw.rect(screen, 'blue', rect_1v1, 1)
    screen.blit(text_surface_1v1, rect_1v1)
    # comp random button
    pygame.draw.rect(screen, 'azure3', rect_comp_random)
    pygame.draw.rect(screen, 'blue', rect_comp_random, 1)
    screen.blit(text_surface_comp_random, rect_comp_random)
    # comp mcts button
    pygame.draw.rect(screen, 'azure3', rect_comp_mcts)
    pygame.draw.rect(screen, 'blue', rect_comp_mcts, 1)
    screen.blit(text_surface_comp_mcts, rect_comp_mcts)
    # back button
    pygame.draw.rect(screen, 'azure3', rect_backButton)
    pygame.draw.rect(screen, 'blue', rect_backButton, 1)
    screen.blit(text_surface_backButton, rect_backButton)

    # help text
    myfont = pygame.font.Font(None, 40)
    helpText1 = myfont.render('Select mode:', True, 'black')
    helpText2 = myfont.render('1v1         ->   Human vs. Human', True, 'black')
    helpText3 = myfont.render('Random ->   vs. Random Move AI', True, 'black')
    helpText4 = myfont.render('MCTS     ->   vs. Monte Carlo Tree Search AI', True, 'black')
    # print help text
    screen.blit(helpText1, (1850, 100))
    screen.blit(helpText2, (1850, 150))
    screen.blit(helpText3, (1850, 200))
    screen.blit(helpText4, (1850, 250))
    pygame.draw.rect(screen, 'blue', (1820, 70, 650, 230), 2)

    mouse_pos = pygame.mouse.get_pos()

    if rect_1v1.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_window_1v1 = True
            alquerque_choosing_window = False

    if rect_comp_random.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_choosing_window = False
            alquerque_window_choose_comp = True
            alquerque_ai = 0

    if rect_comp_mcts.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_choosing_window = False
            alquerque_window_choose_comp = True
            alquerque_ai = 1

    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_choosing_window = False
            starting_window = True


# runs the window where the user has to choose if he wants to be player 1 or 2
def run_alquerque_choosing_comp(screen, text_surface_Player1, text_surface_Player2, text_surface_backButton):
    global alquerque_window_choose_comp
    global alquerque_comp_1
    global alquerque_comp_2
    global alquerque_choosing_window

    screen.fill('grey')
    player1_rect = text_surface_Player1.get_rect(center=(500, 600))
    player2_rect = text_surface_Player2.get_rect(center=(2000, 600))
    rect_backButton = text_surface_backButton.get_rect(center=(1200, 800))
    # player 1 button
    pygame.draw.rect(screen, 'azure3', player1_rect)
    pygame.draw.rect(screen, 'blue', player1_rect, 1)
    screen.blit(text_surface_Player1, player1_rect)
    # player 2 button
    pygame.draw.rect(screen, 'azure3', player2_rect)
    pygame.draw.rect(screen, 'blue', player2_rect, 1)
    screen.blit(text_surface_Player2, player2_rect)
    # back button
    pygame.draw.rect(screen, 'azure3', rect_backButton)
    pygame.draw.rect(screen, 'blue', rect_backButton, 1)
    screen.blit(text_surface_backButton, rect_backButton)

    # help box
    myFont = pygame.font.Font(None, 50)
    text_surface_choose_player = myFont.render('Choose your player!', True, 'black')
    screen.blit(text_surface_choose_player, (2000, 100))
    pygame.draw.rect(screen, 'blue', (1980, 80, 380, 70), 2)

    mouse_pos = pygame.mouse.get_pos()

    if player1_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_window_choose_comp = False
            # variable for player choosing player1
            alquerque_comp_1 = True

    if player2_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_window_choose_comp = False
            # variable for player choosing player2
            alquerque_comp_2 = True

    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            alquerque_window_choose_comp = False
            alquerque_choosing_window = True


# runs the vs-comp game mode
def run_alquerque_comp(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                       text_surface_comp, text_surface_move, player1_rect, player2_rect, newGame_rect, move_rect,
                       player, text_surface_human, text_surface_backButton):
    global gameOver
    global move
    global turn
    global current_board
    global illegal_move
    global alquerque_ai
    global alquerque_window_choose_comp
    global alquerque_comp_1
    global alquerque_comp_2
    global path
    global changes
    global animationRunning
    global oldBoard
    global coordinateList
    global positionalIndex

    if player == 1:
        text_Player1 = text_surface_human
        text_Player2 = text_surface_comp
    else:
        text_Player1 = text_surface_comp
        text_Player2 = text_surface_human

    # draw the board and the buttons and everything that is not going to change
    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, text_Player1, text_Player2, text_surface_backButton)
    drawPlayerRectangle(screen, player1_rect, player2_rect)
    draw_circles(screen, move)

    mouse_pos = pygame.mouse.get_pos()

    # checks if newGame button is pressed
    if newGame_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            reset_global_variables()
            draw_basics(screen, board_surface, text_surface_NewGame, text_Player1,
                        text_Player2, text_surface_move, text_Player1, text_Player2, text_surface_backButton)
            drawBoard(screen, current_board)
            drawPlayerRectangle(screen, player1_rect, player2_rect)

    if animationRunning:
        animateAiMove(screen)
    else:
        drawBoard(screen, current_board)
        draw_circles(screen, move)
        # check if game is over
        gameOver = check_if_game_over(current_board)
        if gameOver:
            print_game_over(screen, turn * (-1))

        if turn == player:

            # get Rectangle id if one is pressed
            pressedRectangleId = check_if_board_rectangle_is_Pressed()

            # check if rectangle is pressed and if game still running and if rectangle already pressed
            if (pressedRectangleId != -1) and (gameOver != True) and (
                    already_pressed(pressedRectangleId, move) == False):
                # save rectangle id in move list
                move.append(pressedRectangleId)
                illegal_move = False

            # check if move button is pressed
            if move_rect.collidepoint(mouse_pos):
                buttons = pygame.mouse.get_pressed()
                if buttons[0] and (len(move) > 0):
                    # check if legal move was made
                    # returns a new board, if move was legal, returns current board otherwise
                    newBoard = alq.update_current_board(current_board, move, turn)
                    # if legal move was made change all the variables and print, if not
                    if newBoard != current_board:
                        # set all the new variables
                        current_board = newBoard
                        move = []
                        turn = turn * (-1)
                        draw_basics(screen, board_surface, text_surface_NewGame, text_Player1,
                                    text_Player2, text_surface_move, text_Player1, text_Player2,
                                    text_surface_backButton)
                        if turn == 1:
                            pygame.draw.rect(screen, 'green', player1_rect, 5)
                        else:
                            pygame.draw.rect(screen, 'green', player2_rect, 5)
                        drawBoard(screen, current_board)
                    else:
                        move = []
                        draw_basics(screen, board_surface, text_surface_NewGame, text_Player1,
                                    text_Player2, text_surface_move, text_Player1, text_Player2,
                                    text_surface_backButton)
                        if turn == 1:
                            pygame.draw.rect(screen, 'green', player1_rect, 5)
                        else:
                            pygame.draw.rect(screen, 'green', player2_rect, 5)
                        drawBoard(screen, current_board)
                        illegal_move = True

        elif (turn == player * (-1)) and (gameOver == False):
            path = []
            changes = []
            if alquerque_ai == 0:
                newBoard, path = ai.get_AI_move_random_alq(current_board, turn)
                changes = alq.getRemovedStonesIndexes(current_board, newBoard, turn)
                oldBoard = current_board[:]
                current_board = newBoard
            if alquerque_ai == 1:
                newBoard, path = ai.get_AI_move_mc_tree_search(current_board, turn, 500, 0)
                changes = alq.getRemovedStonesIndexes(current_board, newBoard, turn)
                oldBoard = current_board[:]
                current_board = newBoard
            turn = turn * (-1)
            draw_basics(screen, board_surface, text_surface_NewGame, text_Player1,
                        text_Player2, text_surface_move, text_Player1, text_Player2, text_surface_backButton)
            if turn == 1:
                pygame.draw.rect(screen, 'green', player1_rect, 5)
            else:
                pygame.draw.rect(screen, 'green', player2_rect, 5)
            coordinateList = getCoordinateList()
            positionalIndex = 0
            animationRunning = True

    # check if back button is pressed
    rect_backButton = text_surface_backButton.get_rect(topleft=(2000, 1000))
    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            reset_global_variables()
            alquerque_comp_1 = False
            alquerque_comp_2 = False
            alquerque_window_choose_comp = True


# runs the 1v1 game-mode
def run_alquerque_1v1(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                      text_surface_move, player1_rect, player2_rect, newGame_rect, move_rect, text_surface_human,
                      text_surface_backButton):
    global gameOver
    global move
    global turn
    global current_board
    global illegal_move
    global alquerque_window_1v1
    global alquerque_choosing_window
    # draw the board and the buttons and everything that is not going to change
    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, text_surface_human, text_surface_human, text_surface_backButton)
    drawBoard(screen, current_board)
    drawPlayerRectangle(screen, player1_rect, player2_rect)
    draw_circles(screen, move)

    # Get mouse Position
    mouse_pos = pygame.mouse.get_pos()

    # checks if back button is pressed
    rect_backButton = text_surface_backButton.get_rect(topleft=(2000, 1000))
    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            reset_global_variables()
            alquerque_window_1v1 = False
            alquerque_choosing_window = True

    # checks if newGame button is pressed
    if newGame_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            reset_global_variables()
            draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                        text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                        text_surface_backButton)
            drawBoard(screen, current_board)
            drawPlayerRectangle(screen, player1_rect, player2_rect)

    # get Rectangle id if one is pressed
    pressedRectangleId = check_if_board_rectangle_is_Pressed()

    # check if rectangle is pressed and if game still running and if rectangle already pressed
    if (pressedRectangleId != -1) and (gameOver != True) and (already_pressed(pressedRectangleId, move) == False):
        # save rectangle id in move list
        move.append(pressedRectangleId)
        illegal_move = False

    # check if move button is pressed
    if move_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0] and (len(move) > 0):
            # check if legal move was made
            # returns a new board, if move was legal, returns current board otherwise
            newBoard = alq.update_current_board(current_board, move, turn)
            # if legal move was made change all the variables and print, if not
            if newBoard != current_board:
                # set all the new variables
                current_board = newBoard
                move = []
                turn = turn * (-1)
                draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                            text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                            text_surface_backButton)
                if turn == 1:
                    pygame.draw.rect(screen, 'green', player1_rect, 5)
                else:
                    pygame.draw.rect(screen, 'green', player2_rect, 5)
                drawBoard(screen, current_board)
            else:
                move = []
                draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                            text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                            text_surface_backButton)
                if turn == 1:
                    pygame.draw.rect(screen, 'green', player1_rect, 5)
                else:
                    pygame.draw.rect(screen, 'green', player2_rect, 5)
                drawBoard(screen, current_board)
                illegal_move = True

    # check if game is over
    gameOver = check_if_game_over(current_board)
    if gameOver:
        print_game_over(screen, turn * (-1))
