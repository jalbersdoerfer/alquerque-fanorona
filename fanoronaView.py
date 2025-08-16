import pygame
import ai
import alquerque
import fanorona
import fanorona as fan
import alquerqueView as alqView

board_coordinates_fanorona = [(80, 150), (310, 150), (540, 150), (770, 150), (1005, 150), (1235, 150), (1465, 150),
                              (1695, 150), (1930, 150),
                              (80, 370), (310, 370), (540, 370), (770, 370), (1005, 370), (1235, 370), (1465, 370),
                              (1695, 370), (1930, 370),
                              (80, 600), (310, 600), (540, 600), (770, 600), (1005, 600), (1235, 600), (1465, 600),
                              (1695, 600), (1930, 600),
                              (80, 830), (310, 830), (540, 830), (770, 830), (1005, 830), (1235, 830), (1465, 830),
                              (1695, 830), (1930, 830),
                              (80, 1060), (310, 1060), (540, 1060), (770, 1060), (1005, 1060), (1235, 1060),
                              (1465, 1060), (1695, 1060), (1930, 1060)]

# the window variables to check which window to show
fanorona_window_1v1 = False
fanorona_choosing_window = False
fanorona_window_choose_comp = False
fanorona_comp_1 = False
fanorona_comp_2 = False
isMoved = False
forbidden_fields = []
fanorona_ai = 0

# the starting fanorona board (1 is red and always player 1, 0 is an empty field and -1 a black field)
current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, -1, 1, 0, -1, 1, -1, 1,
                 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
# variable to know who has to move
turn = 1  # player1 is always 1 (Red)

gameOver = False

# list for saving the user input (the fields he clicked on)
move = []

illegal_move = False

# the index of the field the user choose to move with (has to be saved since multiple moves in a row are possible in
# fanorona
movingPieceIndex = -1

helpButtonPressed = False

# the list of fields the AI moved (important for printing the path of the AI-move)
path = []

# the list of stones that the AI removed (important for printing)
changes = []

# locks the user input if the animation of the AI-move is still running
animationRunning = False

# saves the board before the AI-move (for printing the AI-move)
oldBoard = []

# list with the coordinates for the AI-move (for printing the actual move)
coordinateList = []

# running variable to iterate through coordinateList (printing the AI-move)
positionalIndex = 0

# is set to false when the next user input was made
printAiLines = False

# create rectangles at board coordinates to print on them
transparent_board_field_surface = pygame.Surface((100, 100))
transparent_board_field_surface.fill('red')
board_rectangles = []
for i in board_coordinates_fanorona:
    rect = transparent_board_field_surface.get_rect(center=i)
    board_rectangles.append(rect)


# resets all the changed global variables for a new game
def reset_global_variables():
    global current_board
    global turn
    global gameOver
    global move
    global illegal_move
    global isMoved
    global movingPieceIndex
    global forbidden_fields
    global path
    global changes
    global animationRunning
    global oldBoard
    global coordinateList
    global positionalIndex
    global printAiLines

    current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, -1, 1, 0, -1, 1, -1,
                     1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    turn = 1
    gameOver = False
    move = []
    illegal_move = False
    isMoved = False
    movingPieceIndex = -1
    forbidden_fields = []
    path = []
    changes = []
    animationRunning = False
    oldBoard = []
    coordinateList = []
    positionalIndex = 0
    printAiLines = False


# checks all the rectangles if one is pressed, if so return the id of the rectangle
def check_if_board_rectangle_is_Pressed():
    for recID in range(len(board_rectangles)):
        if board_rectangles[recID].collidepoint(pygame.mouse.get_pos()):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                return recID
    # no rectangle pressed
    return -1


# prints the illegal move rectangle
def print_illegal_move(screen):
    my_font = pygame.font.Font(None, 80)
    ill_surface = my_font.render('Illegal Move!!', True, 'blue')
    ill_rect = ill_surface.get_rect(topleft=(2100, 800))
    pygame.draw.rect(screen, 'green', ill_rect)
    screen.blit(ill_surface, ill_rect)


# draws a given board on the screen
def drawBoard(screen, board):
    for myIndex in range(len(board_coordinates_fanorona)):
        if board[myIndex] == -1:
            pygame.draw.circle(screen, 'black', board_coordinates_fanorona[myIndex], 60)
        elif board[myIndex] == 1:
            pygame.draw.circle(screen, 'brown', board_coordinates_fanorona[myIndex], 60)


# draws the move  (the green line and the yellow circles) the AI-made
def drawAiLinesAndCircles(screen):
    global path
    global oldBoard
    global current_board
    removedStones = []
    for myIndex in range(len(current_board)):
        if (oldBoard[myIndex] == turn) and (current_board[myIndex] != turn):
            removedStones.append(myIndex)

    for element in removedStones:
        pygame.draw.circle(screen, 'yellow', board_coordinates_fanorona[element], 60, 5)
    for myIndex in range(len(path)):
        if myIndex < len(path) - 1:
            pygame.draw.line(screen, 'green', board_coordinates_fanorona[path[myIndex]],
                             board_coordinates_fanorona[path[myIndex + 1]], 12)


# draws the board without the stone that moves over the board (path[0]) and then the stone each time at
# a new position
def animateAiMove(screen):
    global animationRunning
    global positionalIndex
    global oldBoard
    global path
    global coordinateList
    global turn
    global printAiLines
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
        printAiLines = True


# creates the list of coordinates the moving stone from the AI-move has to be printed
# from one node to the next print the stone at 100 different coordinates
def getCoordinateList():
    global path
    dummyCoordinateList = []
    for myIndex in range(len(path)):
        # check if we didn't reach the last node
        if myIndex < len(path) - 1:
            coordinate1 = board_coordinates_fanorona[path[myIndex]]
            coordinate2 = board_coordinates_fanorona[path[myIndex + 1]]
            for x in range(50):
                newX = x * ((coordinate2[0] - coordinate1[0]) / 50) + coordinate1[0]
                newY = x * ((coordinate2[1] - coordinate1[1]) / 50) + coordinate1[1]
                dummyCoordinateList.append((newX, newY))
    return dummyCoordinateList


# draws everything that doesn't move (background and buttons)
def draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, actual_player_1, actual_player_2, text_surface_done, text_surface_backButton,
                text_surf_help):
    global illegal_move

    rect_backButton = text_surface_backButton.get_rect(topleft=(2100, 800))
    rect_helpButton = text_surf_help.get_rect(topleft=(2100, 400))

    # actually drawing the stuff to the surface
    screen.fill('grey')
    screen.blit(board_surface, (50, 105))
    # newgame Button
    newGame_rect = text_surface_NewGame.get_rect(topleft=(2100, 700))
    pygame.draw.rect(screen, 'azure3', newGame_rect)
    pygame.draw.rect(screen, 'blue', newGame_rect, 1)
    screen.blit(text_surface_NewGame, (2100, 700))
    # move button
    move_rect = text_surface_move.get_rect(topleft=(2100, 500))
    pygame.draw.rect(screen, 'azure3', move_rect)
    pygame.draw.rect(screen, 'blue', move_rect, 1)
    screen.blit(text_surface_move, (2100, 500))
    # done button
    done_rect = text_surface_done.get_rect(topleft=(2100, 600))
    pygame.draw.rect(screen, 'azure3', done_rect)
    pygame.draw.rect(screen, 'blue', done_rect, 1)
    screen.blit(text_surface_done, (2100, 600))

    screen.blit(text_surface_Player1, (2010, 1000))
    screen.blit(text_surface_Player2, (2010, 150))
    screen.blit(actual_player_1, (2250, 1000))
    screen.blit(actual_player_2, (2250, 150))

    # back button
    pygame.draw.rect(screen, 'azure3', rect_backButton)
    pygame.draw.rect(screen, 'blue', rect_backButton, 1)
    screen.blit(text_surface_backButton, rect_backButton)
    # help button
    pygame.draw.rect(screen, 'azure3', rect_helpButton)
    pygame.draw.rect(screen, 'blue', rect_helpButton, 1)
    screen.blit(text_surf_help, rect_helpButton)

    if illegal_move:
        print_illegal_move(screen)


# returns true if either 1 or -1 is not in the list
def check_if_game_over(currentBoard):
    if (1 in currentBoard) and (-1 in currentBoard):
        return False
    else:
        return True


# prints the "you won" window if game is over
def print_game_over(screen, board):
    if 1 in board:
        playerTurn = 1
    else:
        playerTurn = -1

    my_font = pygame.font.Font(None, 80)
    if playerTurn == 1:
        win_surface = my_font.render('Player 1 won', True, 'blue')
    else:
        win_surface = my_font.render('Player 2 won', True, 'blue')
    text_rect = win_surface.get_rect(center=(1200, 600))
    pygame.draw.rect(screen, 'green', text_rect)
    screen.blit(win_surface, text_rect)


# the user can't move on a field he already visited or if it is on the same line as the move he just made
# the fields he can't visit are in the forbiddens list
def legal_continuation(myMove, forbiddens):
    if len(myMove) < 2:
        return False
    if myMove[1] in forbiddens:
        return False
    else:
        return True


def already_pressed(recID, myMove):
    if recID in myMove:
        return True
    else:
        return False


# draws the green circles around the fields the user clicked on
def draw_circles(screen, myMove):
    for singleMove in myMove:
        pygame.draw.circle(screen, 'green', board_coordinates_fanorona[singleMove], 60, 5)


# draws the green rectangle around the player whos turn it is
def drawPlayerRectangle(screen, player1_rect, player2_rect):
    global turn
    if turn == 1:
        pygame.draw.rect(screen, 'green', player1_rect, 5)
    else:
        pygame.draw.rect(screen, 'green', player2_rect, 5)


# runs the window where the user can choose if he wants to play 1v1 or vs the computer
def run_fanorona_choosing(screen, text_surface_1v1, rect_1v1, text_surface_comp_random, rect_comp_random,
                          text_surface_comp_mcts, rect_comp_mcts, text_surface_backButton):
    global fanorona_window_1v1
    global fanorona_choosing_window
    global fanorona_window_choose_comp
    global fanorona_ai

    rect_backButton = text_surface_backButton.get_rect(topleft=(1200, 1000))

    screen.fill('grey')
    # 1v1 button
    pygame.draw.rect(screen, 'azure3', rect_1v1)
    pygame.draw.rect(screen, 'blue', rect_1v1, 1)
    screen.blit(text_surface_1v1, rect_1v1)
    # random comp button
    pygame.draw.rect(screen, 'azure3', rect_comp_random)
    pygame.draw.rect(screen, 'blue', rect_comp_random, 1)
    screen.blit(text_surface_comp_random, rect_comp_random)
    # mcts button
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
            fanorona_window_1v1 = True
            fanorona_choosing_window = False

    if rect_comp_random.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            fanorona_choosing_window = False
            fanorona_window_choose_comp = True
            fanorona_ai = 0

    if rect_comp_mcts.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            fanorona_choosing_window = False
            fanorona_window_choose_comp = True
            fanorona_ai = 1

    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            fanorona_choosing_window = False
            alqView.starting_window = True


# runs the window where the user has to choose if he wants to be player 1 or 2
def run_fanorona_choosing_comp(screen, text_surface_Player1, text_surface_Player2, text_surface_backButton):
    global fanorona_window_choose_comp
    global fanorona_comp_1
    global fanorona_comp_2
    global fanorona_choosing_window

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
            fanorona_window_choose_comp = False
            # variable for player choosing player1
            fanorona_comp_1 = True

    if player2_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            fanorona_window_choose_comp = False
            # variable for player choosing player2
            fanorona_comp_2 = True

    if rect_backButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            fanorona_window_choose_comp = False
            fanorona_choosing_window = True


# runs the window where all the help information for playing the game will be printed
def run_help_button_pressed(screen):
    global helpButtonPressed
    my_font = pygame.font.Font(None, 80)
    okButton = my_font.render('OK', True, 'black')
    okButton_rect = okButton.get_rect(center=(850, 1030))
    helpSurface = pygame.Surface((710, 950))
    helpSurface.fill('grey')

    screen.blit(helpSurface, (500, 120))
    screen.blit(okButton, okButton_rect)

    # Text
    myFont = pygame.font.Font(None, 25)
    helpText1 = myFont.render('Rules:', True, 'red')
    helpText2 = myFont.render('-> Red begins', True, 'black')
    helpText3 = myFont.render('-> You have to move every round', True, 'black')
    helpText4 = myFont.render('-> You can only move along a black line to the next free node', True, 'black')
    helpText5 = myFont.render('-> You can capture a piece by moving towards it or away from it, but not both',
                              True, 'black')
    helpText6 = myFont.render('-> All the enemy pieces in this line will then be removed', True, 'black')
    helpText7 = myFont.render('-> You have to capture a piece if possible', True, 'black')
    helpText8 = myFont.render('-> You can go on capturing if you leave the line and move to a node you didn\'t ', True,
                              'black')
    helpText9 = myFont.render('   visit before', True, 'black')
    helpText10 = myFont.render('-> You win if you capture all the enemy pieces', True, 'black')
    helpText11 = myFont.render('How to play:', True, 'red')
    helpText12 = myFont.render('1. Click on the piece you want to move', True, 'black')
    helpText13 = myFont.render('2. Click on the target field', True, 'black')
    helpText14 = myFont.render('3. Click on the pieces you want to remove', True, 'black')
    helpText15 = myFont.render('4. Click the move button to execute the move', True, 'black')
    helpText16 = myFont.render('5. You can go on capturing according to the rules. If you are done', True, 'black')
    helpText17 = myFont.render('   click the done button to end your turn', True, 'black')

    screen.blit(helpText1, (550, 150))
    screen.blit(helpText2, (550, 200))
    screen.blit(helpText3, (550, 250))
    screen.blit(helpText4, (550, 300))
    screen.blit(helpText5, (550, 350))
    screen.blit(helpText6, (550, 400))
    screen.blit(helpText7, (550, 450))
    screen.blit(helpText8, (550, 500))
    screen.blit(helpText9, (550, 550))
    screen.blit(helpText10, (550, 600))
    screen.blit(helpText11, (550, 650))
    screen.blit(helpText12, (550, 700))
    screen.blit(helpText13, (550, 750))
    screen.blit(helpText14, (550, 800))
    screen.blit(helpText15, (550, 850))
    screen.blit(helpText16, (550, 900))
    screen.blit(helpText17, (550, 950))
    pygame.draw.rect(screen, 'blue', (500, 120, 710, 950), 2)

    # check if ok button is pressed
    mouse_pos = pygame.mouse.get_pos()
    if okButton_rect.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            helpButtonPressed = False


# runs the 1v1 game-mode
def run_fanorona_1v1(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                     text_surface_move, player1_rect, player2_rect, newGame_rect, move_rect, text_surface_human,
                     text_surface_done, done_rect, text_surface_backButton, text_surf_help):
    global gameOver
    global move
    global turn
    global current_board
    global illegal_move
    global isMoved
    global movingPieceIndex
    global forbidden_fields
    global fanorona_window_1v1
    global fanorona_choosing_window
    global helpButtonPressed
    # draw the board and the buttons and everything that is not going to change
    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, text_surface_human, text_surface_human, text_surface_done, text_surface_backButton,
                text_surf_help)
    drawBoard(screen, current_board)
    drawPlayerRectangle(screen, player1_rect, player2_rect)
    draw_circles(screen, move)

    # Get mouse Position
    mouse_pos = pygame.mouse.get_pos()

    # checks if help button is pressed
    rect_helpButton = text_surf_help.get_rect(topleft=(2100, 400))
    if rect_helpButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            helpButtonPressed = True

    if helpButtonPressed:
        run_help_button_pressed(screen)
    else:
        # checks if back button is pressed
        rect_backButton = text_surface_backButton.get_rect(topleft=(2100, 800))
        if rect_backButton.collidepoint(mouse_pos):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                reset_global_variables()
                fanorona_window_1v1 = False
                fanorona_choosing_window = True

        # checks if newGame button is pressed
        if newGame_rect.collidepoint(mouse_pos):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                reset_global_variables()
                draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                            text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                            text_surface_done, text_surface_backButton, text_surf_help)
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
                if legal_continuation(move, forbidden_fields):
                    newBoard = fan.update_current_board(current_board, move, turn, isMoved, movingPieceIndex)
                else:
                    newBoard = current_board[:]

                # if legal move was made change all the variables and print
                if newBoard != current_board:
                    # set all the new variables
                    current_board = newBoard
                    movingPieceIndex = move[1]

                    if len(forbidden_fields) > 0:
                        forbidden_fields = forbidden_fields[:-1]
                        forbidden_fields.append(move[1])
                        diagonalNodeIndex = fanorona.diagonals[move[0]][fanorona.neighbourhoods[move[0]].index(move[1])]
                        forbidden_fields.append(diagonalNodeIndex)
                    else:
                        forbidden_fields.append(move[0])
                        forbidden_fields.append(move[1])
                        diagonalNodeIndex = fanorona.diagonals[move[0]][fanorona.neighbourhoods[move[0]].index(move[1])]
                        forbidden_fields.append(diagonalNodeIndex)

                    move = []
                    isMoved = True
                    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                                text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                                text_surface_done, text_surface_backButton, text_surf_help)
                    if turn == 1:
                        pygame.draw.rect(screen, 'green', player1_rect, 5)
                    else:
                        pygame.draw.rect(screen, 'green', player2_rect, 5)
                    drawBoard(screen, current_board)
                else:
                    move = []
                    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                                text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                                text_surface_done, text_surface_backButton, text_surf_help)
                    if turn == 1:
                        pygame.draw.rect(screen, 'green', player1_rect, 5)
                    else:
                        pygame.draw.rect(screen, 'green', player2_rect, 5)
                    drawBoard(screen, current_board)
                    illegal_move = True

        # check if done button is pressed
        if done_rect.collidepoint(mouse_pos):
            buttons = pygame.mouse.get_pressed()
            if buttons[0] and isMoved:
                turn = turn * (-1)
                isMoved = False
                illegal_move = False
                move = []
                forbidden_fields = []
                draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                            text_surface_Player2, text_surface_move, text_surface_human, text_surface_human,
                            text_surface_done, text_surface_backButton, text_surf_help)
                if turn == 1:
                    pygame.draw.rect(screen, 'green', player1_rect, 5)
                else:
                    pygame.draw.rect(screen, 'green', player2_rect, 5)
                drawBoard(screen, current_board)

        # check if game is over
        gameOver = check_if_game_over(current_board)
        if gameOver:
            print_game_over(screen, current_board)


# runs the vs-comp game mode
def run_fanorona_comp(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                      text_surface_Player2, text_surface_comp, text_surface_move, player1_rect,
                      player2_rect, newGame_rect, move_rect, player, text_surface_human,
                      text_surface_done, done_rect, text_surface_backButton, text_surf_help):
    global gameOver
    global move
    global turn
    global current_board
    global illegal_move
    global isMoved
    global movingPieceIndex
    global forbidden_fields
    global fanorona_ai
    global fanorona_window_choose_comp
    global fanorona_comp_1
    global fanorona_comp_2
    global helpButtonPressed
    global path
    global changes
    global animationRunning
    global oldBoard
    global coordinateList
    global positionalIndex
    global printAiLines

    if player == 1:
        text_Player1 = text_surface_human
        text_Player2 = text_surface_comp
    else:
        text_Player1 = text_surface_comp
        text_Player2 = text_surface_human

    # draw the board and the buttons and everything that is not going to change
    draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1, text_surface_Player2,
                text_surface_move, text_Player1, text_Player2, text_surface_done, text_surface_backButton,
                text_surf_help)
    drawPlayerRectangle(screen, player1_rect, player2_rect)
    draw_circles(screen, move)

    # Get mouse Position
    mouse_pos = pygame.mouse.get_pos()

    # checks if help button is pressed
    rect_helpButton = text_surf_help.get_rect(topleft=(2100, 400))
    if rect_helpButton.collidepoint(mouse_pos):
        buttons = pygame.mouse.get_pressed()
        if buttons[0]:
            helpButtonPressed = True

    if helpButtonPressed:
        run_help_button_pressed(screen)
    else:
        # checks if newGame button is pressed
        if newGame_rect.collidepoint(mouse_pos):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                reset_global_variables()
                draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                            text_surface_Player2, text_surface_move, text_Player1, text_Player2,
                            text_surface_done, text_surface_backButton, text_surf_help)
                drawBoard(screen, current_board)
                drawPlayerRectangle(screen, player1_rect, player2_rect)
        # user inputs except the new game and help button are locked until the animation of the ai-move is finished
        if animationRunning:
            animateAiMove(screen)
        else:
            drawBoard(screen, current_board)
            draw_circles(screen, move)
            if printAiLines:
                drawAiLinesAndCircles(screen)

            # check if game is over
            gameOver = check_if_game_over(current_board)
            if gameOver:
                print_game_over(screen, current_board)

            if player == turn:
                # get Rectangle id if one is pressed
                pressedRectangleId = check_if_board_rectangle_is_Pressed()

                # check if rectangle is pressed and if game still running and if rectangle already pressed
                if (pressedRectangleId != -1) and (gameOver != True) and (
                        already_pressed(pressedRectangleId, move) == False):
                    # save rectangle id in move list
                    move.append(pressedRectangleId)
                    illegal_move = False
                    printAiLines = False

                # check if move button is pressed
                if move_rect.collidepoint(mouse_pos):
                    buttons = pygame.mouse.get_pressed()
                    if buttons[0] and (len(move) > 0):
                        # check if legal move was made
                        # returns a new board, if move was legal, returns current board otherwise
                        if legal_continuation(move, forbidden_fields):
                            newBoard = fan.update_current_board(current_board, move, turn, isMoved, movingPieceIndex)
                        else:
                            newBoard = current_board[:]

                        # if legal move was made change all the variables and print, if not
                        if newBoard != current_board:
                            # set all the new variables
                            current_board = newBoard
                            movingPieceIndex = move[1]

                            if len(forbidden_fields) > 0:
                                forbidden_fields = forbidden_fields[:-1]
                                forbidden_fields.append(move[1])
                                diagonalNodeIndex = fanorona.diagonals[move[0]][
                                    fanorona.neighbourhoods[move[0]].index(move[1])]
                                forbidden_fields.append(diagonalNodeIndex)
                            else:
                                forbidden_fields.append(move[0])
                                forbidden_fields.append(move[1])
                                diagonalNodeIndex = fanorona.diagonals[move[0]][
                                    fanorona.neighbourhoods[move[0]].index(move[1])]
                                forbidden_fields.append(diagonalNodeIndex)

                            move = []
                            isMoved = True
                            draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                                        text_surface_Player2, text_surface_move, text_Player1, text_Player2,
                                        text_surface_done, text_surface_backButton, text_surf_help)
                            if turn == 1:
                                pygame.draw.rect(screen, 'green', player1_rect, 5)
                            else:
                                pygame.draw.rect(screen, 'green', player2_rect, 5)
                            drawBoard(screen, current_board)
                        else:
                            move = []
                            draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                                        text_surface_Player2, text_surface_move, text_Player1, text_Player2,
                                        text_surface_done, text_surface_backButton, text_surf_help)
                            if turn == 1:
                                pygame.draw.rect(screen, 'green', player1_rect, 5)
                            else:
                                pygame.draw.rect(screen, 'green', player2_rect, 5)
                            drawBoard(screen, current_board)
                            illegal_move = True

                # check if done button is pressed
                if done_rect.collidepoint(mouse_pos):
                    buttons = pygame.mouse.get_pressed()
                    if buttons[0] and isMoved:
                        turn = turn * (-1)
                        isMoved = False
                        illegal_move = False
                        move = []
                        forbidden_fields = []
                        draw_basics(screen, board_surface, text_surface_NewGame, text_surface_Player1,
                                    text_surface_Player2, text_surface_move, text_Player1, text_Player2,
                                    text_surface_done, text_surface_backButton, text_surf_help)
                        if turn == 1:
                            pygame.draw.rect(screen, 'green', player1_rect, 5)
                        else:
                            pygame.draw.rect(screen, 'green', player2_rect, 5)
                        drawBoard(screen, current_board)

            elif (player == turn * (-1)) and (gameOver == False):
                if fanorona_ai == 0:
                    newBoard, path = ai.get_AI_move_random_fan(current_board, turn)
                    changes = alquerque.getRemovedStonesIndexes(current_board, newBoard, turn)
                    oldBoard = current_board[:]
                    current_board = newBoard
                if fanorona_ai == 1:
                    newBoard, path = ai.get_AI_move_mc_tree_search(current_board, turn, 100, 1)
                    changes = alquerque.getRemovedStonesIndexes(current_board, newBoard, turn)
                    oldBoard = current_board[:]
                    current_board = newBoard
                turn = turn * (-1)
                draw_basics(screen, board_surface, text_surface_NewGame, text_Player1,
                            text_Player2, text_surface_move, text_Player1, text_Player2, text_surface_done,
                            text_surface_backButton, text_surf_help)
                if turn == 1:
                    pygame.draw.rect(screen, 'green', player1_rect, 5)
                else:
                    pygame.draw.rect(screen, 'green', player2_rect, 5)
                coordinateList = getCoordinateList()
                positionalIndex = 0
                animationRunning = True

        # check if back button is pressed
        rect_backButton = text_surface_backButton.get_rect(topleft=(2100, 800))
        if rect_backButton.collidepoint(mouse_pos):
            buttons = pygame.mouse.get_pressed()
            if buttons[0]:
                reset_global_variables()
                fanorona_comp_1 = False
                fanorona_comp_2 = False
                fanorona_window_choose_comp = True
