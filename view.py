import pygame

from Utilities import utils
from Utilities.button import Button
from fanorona import GameFanorona
from player import Player
from Utilities.text import Text
from alquerque import GameAlquerque


def quit_game():
    """ Callback for quit button. """
    pygame.quit()
    exit()


class Screen:
    """ This is the super class for all screens (Menu, help screen, etc. )"""

    def __init__(self, app):
        # Reference on game app. For example to change screens
        self.app = app

    def handle_event(self, event):
        """ Gets called when a mouse click or keyboard entry happens in the screen """
        pass

    def update(self):
        """ Update the logic (e.g. animations, states)"""
        pass

    def draw(self, screen):
        """ Everything gets drawn here. """
        pass


class MainMenuScreen(Screen):
    """ This class is for the main menu screen where you can choose between the two games and quit the program. """

    def __init__(self, app):
        super().__init__(app)
        self.font = pygame.font.Font(None, 120)
        self.text = self.font.render('Choose your game!', True, 'black')
        self.text_rect = self.text.get_rect(center=(1250, 200))
        # Create buttons with actions
        self.buttons = [
            Button(
                text='Alquerque',
                pos=(1000,300),
                size=(400,100),
                callback=self.choose_alquerque,
                font=pygame.font.Font(None, 80)
            ),
            Button(
                text='Fanorona',
                pos=(1000, 450),
                size=(400, 100),
                callback=self.choose_fanorona,
                font=pygame.font.Font(None, 80)
            ),
            Button(
                text='Quit',
                pos=(1000, 600),
                size=(400, 100),
                callback=quit_game,
                font=pygame.font.Font(None, 80)
            )
        ]

    def handle_event(self, event):
        """ Passes the event to all clickable objects in the screen. The objects themselves check if
         they were clicked"""
        for button in self.buttons:
            button.handle_event(event)

    def draw(self, screen):
        """ For description see super class."""
        # Background
        screen.fill('grey')
        # Menu text
        screen.blit(self.text, self.text_rect)
        # Buttons
        for button in self.buttons:
            button.draw(screen)

    def choose_alquerque(self):
        """ Callback for alquerque button. """
        self.app.active_screen = ChooseModeScreen(self.app, 'alq')

    def choose_fanorona(self):
        """ Callback for fanorona button. """
        self.app.active_screen = ChooseModeScreen(self.app, 'fan')


class ChooseModeScreen(Screen):
    """ This class represents the screen where you can choose weather you want to play 1v1 or against an AI-Agent"""

    def __init__(self, app, selected_game):
        super().__init__(app)
        self.font = pygame.font.Font(None, 80)
        self.text = self.font.render('Choose your opponent: ', True, 'black')
        self.text_rect = self.text.get_rect(center=(1250,200))
        self.selected_game = selected_game  # remembers what game you picket the screen before
        self.buttons = [
            Button(
                text='vs. Human',
                pos=(1000, 300),
                size=(440, 100),
                callback=self.choose_human,
                font=pygame.font.Font(None, 60)
            ),
            Button(
                text='vs. Random-AI',
                pos=(1000, 450),
                size=(440, 100),
                callback=self.choose_random,
                font=pygame.font.Font(None, 60)
            ),
            Button(
                text='vs. MCTS-AI',
                pos=(1000, 600),
                size=(440, 100),
                callback=self.choose_mcts,
                font=pygame.font.Font(None, 60)
            ),
            Button(
                text='Back',
                pos=(1000, 750),
                size=(440, 100),
                callback=self.choose_back,
                font=pygame.font.Font(None, 60)
            )
        ]

    def draw(self, screen):
        """ For description see super class. """
        # Background
        screen.fill('grey')
        # Menu text
        screen.blit(self.text, self.text_rect)
        for button in self.buttons:
            button.draw(screen)

    def handle_event(self, event):
        """ Passes the event to all clickable objects in the screen. The objects themselves check if
                 they were clicked"""
        for button in self.buttons:
            button.handle_event(event)

    def choose_human(self):
        """ Callback for human button. """
        # Create Players for the game
        player1 = Player('Human', 'Player1')
        player2 = Player('Human', 'Player2')
        if self.selected_game == 'alq':
            self.app.active_screen = AlqScreen(self.app, player1, player2, 'chooseMode', 'human')
        else:
            self.app.active_screen = FanScreen(self.app, player1, player2, 'chooseMode', 'human')

    def choose_random(self):
        """ Callback for choose_random button. """
        self.app.active_screen = ChooseColorScreen(self.app, self.selected_game, 'Random-AI')

    def choose_mcts(self):
        """ Callback for mcts_button."""
        self.app.active_screen = ChooseColorScreen(self.app, self.selected_game, 'MCTS-AI')

    def choose_back(self):
        """ Callback for back button. """
        self.app.active_screen = MainMenuScreen(self.app)


class ChooseColorScreen(Screen):
    """ This class represents the screen where you can choose your color (red or black)"""

    def __init__(self, app, selected_game, selected_ai):
        super().__init__(app)
        self.font = pygame.font.Font(None, 80)
        self.text = self.font.render('Choose your color: ', True, 'black')
        self.text_rect = self.text.get_rect(center=(1250, 200))
        self.selected_game = selected_game  # remembers what game you picked the screen before
        self.selected_ai = selected_ai # remembers which AI you picked
        self.buttons = [
            Button(
                text='Red',
                pos=(1000, 300),
                size=(440, 100),
                callback=self.choose_red,
                font=pygame.font.Font(None, 60),
                bg_color='red'
            ),
            Button(
                text='Black',
                pos=(1000, 450),
                size=(440, 100),
                callback=self.choose_black,
                font=pygame.font.Font(None, 60),
                bg_color='gray42'
            ),
            Button(
                text='Back',
                pos=(1000, 600),
                size=(440, 100),
                callback=self.choose_back,
                font=pygame.font.Font(None, 60)
            )
        ]

    def draw(self, screen):
        """ For description see super class. """
        # Background
        screen.fill('grey')
        # Menu text
        screen.blit(self.text, self.text_rect)
        for button in self.buttons:
            button.draw(screen)

    def handle_event(self, event):
        """ Passes the event to all clickable objects in the screen. The objects themselves check if
                 they were clicked"""
        for button in self.buttons:
            button.handle_event(event)

    def choose_red(self):
        """ Callback for choose red button. """
        # Create Players
        player1 = Player('Human', 'Player1')
        player2 = Player(self.selected_ai, 'Player2')
        if self.selected_game == 'alq':
            self.app.active_screen = AlqScreen(self.app, player1, player2,
                                               'chooseColor', self.selected_ai)
        else:
            self.app.active_screen = FanScreen(self.app, player1, player2,
                                               'chooseColor', self.selected_ai)


    def choose_black(self):
        """ Callback for choose black button. """
        # Create Players
        player1 = Player(self.selected_ai, 'Player1')
        player2 = Player('Human', 'Player2')
        if self.selected_game == 'alq':
            self.app.active_screen = AlqScreen(self.app, player1, player2,
                                               'chooseColor', self.selected_ai)
        else:
            self.app.active_screen = FanScreen(self.app, player1, player2,
                                               'chooseColor', self.selected_ai)

    def choose_back(self):
        """ Callback for choose back button. """
        self.app.active_screen = ChooseModeScreen(self.app, self.selected_game)


class AlqScreen(Screen):
    """ This class represents the screen where you can play Alquerque. """

    def __init__(self, app, player1, player2, previous_screen, opponent):
        super().__init__(app)
        self.player1 = player1
        self.player2 = player2
        # Variables for back button
        self.previous_screen = previous_screen
        self.opponent = opponent
        # Font
        self.font = pygame.font.Font(None, 75)
        self.text_font = pygame.font.Font(None, 25)
        # Board surface
        self.board_surface = pygame.image.load('./pictures/AlquerqueBoard.png').convert_alpha()
        # Player texts
        self.player1_text = self.font.render('P1: ' + player1.player_type, True, 'black')
        self.player2_text = self.font.render('P2: ' + player2.player_type, True , 'black')
        # Help Box Text
        self.help_box_text = [
            Text('Rules:',
                 True, 'red', (1800,50), self.text_font),
            Text('-> Red begins',
                 True, 'black', (1800,100), self.text_font),
            Text('-> You have to move every round',
                 True, 'black', (1800, 150), self.text_font),
            Text('-> You can only move along a black line to the next free node',
                 True, 'black', (1800, 200), self.text_font),
            Text('-> You can capture a piece by moving straight over it to the free node behind',
                 True, 'black', (1800, 250), self.text_font),
            Text('-> You have to capture a piece if possible',
                 True, 'black', (1800, 300), self.text_font),
            Text('   (you have to capture multiple enemy pieces with one stone if possible)',
                 True, 'black', (1800, 350), self.text_font),
            Text('-> You win if you capture all the enemy pieces ',
                 True, 'black', (1800, 400), self.text_font),
            Text('How to play:',
                 True, 'red', (1800, 450), self.text_font),
            Text('1. Click on the piece you want to move',
                 True, 'black', (1800, 500), self.text_font),
            Text('2. Click on every field along your path',
                 True, 'black', (1800, 550), self.text_font),
            Text('3. Click the move button to execute the move',
                 True, 'black', (1800, 600), self.text_font),
        ]
        # Buttons
        self.buttons = [
            Button(
                text='New Game',
                pos=(1200, 700),
                size=(440, 100),
                callback=self.new_game,
                font=pygame.font.Font(None, 60),
            ),
            Button(
                text='Move',
                pos=(1200, 500),
                size=(440, 100),
                callback=self.login_move,
                font=pygame.font.Font(None, 60),
            ),
            Button(
                text='Back',
                pos=(2000, 1000),
                size=(440, 100),
                callback=self.back,
                font=pygame.font.Font(None, 60)
            )
        ]
        # Coordinates of the board cells
        self.board_coordinates = [(150, 150), (370, 150), (600, 150), (825, 150), (1050, 150),
                               (150, 370), (370, 370), (600, 370), (825, 370), (1050, 370),
                               (150, 600), (370, 600), (600, 600), (825, 600), (1050, 600),
                               (150, 830), (370, 830), (600, 830), (825, 830), (1050, 830),
                               (150, 1060), (370, 1060), (600, 1060), (825, 1060), (1050, 1060)]
        # Create the board rectangles: i[0]-50 and i[1]-50 makes sure the coordinates represent the center
        self.board_rectangles = [pygame.Rect(i[0]-50, i[1]-50, 100,100) for i in self.board_coordinates]
        # Variable for tracking if there is a game at the moment (None by default)
        self.game = None
        # Variable to track the clicked move by the player
        self.move_path = []
        # Variable for the current_board in the view
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        # Variable to check if an animation is running
        self.animating = False
        # Variable for tracking if the game is over
        self.draw_game_over_animation = False
        # Variable for checking if move is legal
        self.illegal_move = False
        # The animation horizon determines how long the animation should go (e.g. 3 if the move_path is 3)
        self.animation_horizon = 0
        # The animation progress determines how far the animation is already
        self.animation_progress = 0
        # The animation speed determines the speed of the animation.
        self.animation_speed = 0.01

    def reset_settings(self):
        self.game = GameAlquerque(self.player1, self.player2)
        self.move_path = []
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        self.animating = False
        self.draw_game_over_animation = False
        self.illegal_move = False
        self.animation_horizon = 0
        self.animation_progress = 0
        self.animation_speed = 0.02

    def draw(self, screen):
        """ For description see super class. """
        # Background
        screen.fill('grey')
        # Board surface
        screen.blit(self.board_surface, (105, 105))
        # Player texts
        screen.blit(self.player1_text, (1200,1000))
        screen.blit(self.player2_text, (1200, 150))
        # Buttons
        for button in self.buttons:
            button.draw(screen)
        # Draw help box text
        for text in self.help_box_text:
            text.draw(screen)
        # Draw blue rectangle around the help box
        pygame.draw.rect(screen, 'blue', (1780, 30, 660, 600), 2)
        # Check if there is a game
        if not (self.game is None):
            # If a move was made animate the move
            if self.animating:
                utils.draw_animation_board_alq(screen, self.current_board, self.board_coordinates,
                                               self.move_path, self.animation_progress)
                # Draw player rectangle
                utils.draw_player_rectangle(screen, self.player1_text,
                                            self.player2_text, self.game, 1200)
            else:
                # Draw board
                utils.draw_board(screen, self.board_coordinates, self.game)
                # If the game is over draw the game over animation
                if self.draw_game_over_animation:
                    utils.draw_game_over_rec(screen, self.game.winner.player_name, 'alq')
                else:
                    # Draw player rectangle
                    utils.draw_player_rectangle(screen, self.player1_text,
                                                self.player2_text, self.game, 1200)
                    # Draw move path
                    utils.draw_move_path(screen, self.move_path, self.board_coordinates)
                    # If illegal move is true and move path is empty draw the illegal move rectangle
                    if self.illegal_move and (self.move_path == []):
                        utils.draw_illegal_move_rec(screen, 'alq')


    def handle_event(self, event):
        """ Passes the event to all the clickable objects on the screen. """
        # If animating is true then ignore all events
        if self.animating:
            pass
        else:
            # Check if button was pressed
            for button in self.buttons:
                button.handle_event(event)
            # Check if user clicked on a checker cell and add the cell ID to the move path. Also check if the
            # cell was already clicked to make sure no cell gets added twice to the move path
            pressed_cell_id = utils.check_if_any_cell_is_pressed(self.board_rectangles)
            if (pressed_cell_id != -1) and (not (pressed_cell_id in self.move_path)):
                self.move_path.append(pressed_cell_id)

    def update(self):
        """ Updates the game logic and makes the animation. """
        # only do something if there is a game
        if not (self.game is None):
            # check if game is over
            if self.game.game_over and (self.animating == False):
                self.draw_game_over_animation = True
            else:
                # If the current board in game is different from the current board in view a new move was made
                if self.current_board != self.game.current_board:
                    self.animating = True
                    # If animation is complete reset the variables
                    if self.animation_progress >= self.animation_horizon:
                        self.animating = False
                        self.animation_horizon = 0
                        self.animation_progress = 0
                        self.current_board = self.game.current_board
                        self.game.change_current_player()
                        self.move_path = []
                        # now check if the next player is an AI. If so get the move and set the animation
                        if ((self.game.current_player.player_type in ['Random-AI', 'MCTS-AI'])
                                and (self.game.game_over == False)):
                            # Get the turn
                            if self.game.current_player == self.player1:
                                turn = 1
                            else:
                                turn = -1
                            ai_move = self.game.current_player.get_ai_move_alq(self.game, turn)
                            self.move_path = ai_move
                            if self.game.check_move(ai_move):
                                self.illegal_move = False
                                self.animation_horizon = len(ai_move) - 1
                                self.animation_progress = 0
                                self.animating = True
                    else:
                        self.animating = True
                        self.animation_progress = self.animation_progress + self.animation_speed
                else:
                    self.animating = False


    def new_game(self):
        """ Callback for new game button. """
        # Reset the global variables
        self.reset_settings()
        # If player1 is an AI make the first AI-move instantly
        if self.player1.player_type in ['Random-AI', 'MCTS-AI']:
            ai_move = self.player1.get_ai_move_alq(self.game, 1)
            self.move_path = ai_move
            # Check the AI-move and update the board in game
            if self.game.check_move(ai_move):
                self.illegal_move = False
                self.animation_horizon = len(ai_move) - 1
                self.animation_progress = 0
            else:
                self.illegal_move = True
                self.move_path = []



    def login_move(self):
        """ Callback for move button. """
        # If there is a game then give the current move to the game
        if not (self.game is None):
            # Check if move is legal. if not print the illegal move rectangle
            if self.game.check_move(self.move_path):
                # If the move was legal the game gets the new move and updates the board
                self.game.current_move = self.move_path
                self.illegal_move = False
                # since now an animation is to be made set the variables
                # the animation determines how long the animation should be running (len of moves to animate)
                self.animation_horizon = len(self.move_path) - 1
                # set the animation progress to 0
                self.animation_progress = 0
                self.animating = True
            else:
                self.illegal_move = True
                self.move_path = []
        else:
            pass

    def back(self):
        """ Callback for back button. """
        if self.previous_screen == 'chooseMode':
            self.app.active_screen = ChooseModeScreen(self.app, 'alq')
        else:
            self.app.active_screen = ChooseColorScreen(self.app, 'alq', self.opponent)


class FanScreen(Screen):
    """ This class represents the screen where you can play Fanorona. """

    def __init__(self, app, player1, player2, previous_screen, opponent, game = None):
        super().__init__(app)
        self.player1 = player1
        self.player2 = player2
        # Variables for back button
        self.previous_screen = previous_screen
        self.opponent = opponent
        # Font
        self.font = pygame.font.Font(None, 75)
        # Board surface
        self.board_surface = pygame.image.load('./pictures/FanoronaBoard.png').convert_alpha()
        # Player texts
        self.player1_text = self.font.render('P1: ' + player1.player_type, True, 'black')
        self.player2_text = self.font.render('P2: ' + player2.player_type, True , 'black')
        # Buttons
        self.buttons = [
            Button(
                text='new game',
                pos=(2050, 300),
                size=(400, 100),
                callback=self.new_game,
                font=pygame.font.Font(None, 60),
            ),
            Button(
                text='move',
                pos=(2050, 425),
                size=(400, 100),
                callback=self.login_move,
                font=pygame.font.Font(None, 60),
            ),
            Button(
                text='done',
                pos=(2050, 550),
                size=(400, 100),
                callback=self.end_turn,
                font=pygame.font.Font(None, 60)
            ),
            Button(
                text='help',
                pos=(2050, 675),
                size=(400, 100),
                callback=self.help_box,
                font=pygame.font.Font(None, 60)
            ),
            Button(
                text='back',
                pos=(2050, 800),
                size=(400, 100),
                callback=self.back,
                font=pygame.font.Font(None, 60)
            )
        ]
        # Coordinates of the board cells
        self.board_coordinates = [(80, 150), (310, 150), (540, 150), (770, 150), (1005, 150), (1235, 150), (1465, 150),
                              (1695, 150), (1930, 150),
                              (80, 370), (310, 370), (540, 370), (770, 370), (1005, 370), (1235, 370), (1465, 370),
                              (1695, 370), (1930, 370),
                              (80, 600), (310, 600), (540, 600), (770, 600), (1005, 600), (1235, 600), (1465, 600),
                              (1695, 600), (1930, 600),
                              (80, 830), (310, 830), (540, 830), (770, 830), (1005, 830), (1235, 830), (1465, 830),
                              (1695, 830), (1930, 830),
                              (80, 1060), (310, 1060), (540, 1060), (770, 1060), (1005, 1060), (1235, 1060),
                              (1465, 1060), (1695, 1060), (1930, 1060)]
        # Create the board rectangles: i[0]-50 and i[1]-50 makes sure the coordinates represent the center
        self.board_rectangles = [pygame.Rect(i[0] - 50, i[1] - 50, 100, 100) for i in self.board_coordinates]
        # Variable for tracking if there is a game at the moment
        self.game = game
        # Variable to track the clicked move by the player
        self.move_path = []
        # Variable for the current_board in the view
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, -1, 1, 0,
                              -1, 1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        # Variable to check if an animation is running
        self.animating = False
        # Variable for tracking if the game is over
        self.draw_game_over_animation = False
        # Variable for checking if move is legal
        self.illegal_move = False
        # The animation horizon determines how long the animation should go (e.g. 3 if the move_path is 3)
        self.animation_horizon = 0
        # The animation progress determines how far the animation is already
        self.animation_progress = 0
        # The animation speed determines the speed of the animation.
        self.animation_speed = 0.01
        # Remembers the removing stones for the printing of the move
        self.removers = []
        # Track if an AI-move was animated
        self.ai_animating = False

    def reset_settings(self):
        self.game = GameFanorona(self.player1, self.player2)
        self.move_path = []
        self.current_board = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, -1, 1, 0,
                              -1, 1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        self.animating = False
        self.draw_game_over_animation = False
        self.illegal_move = False
        self.animation_horizon = 0
        self.animation_progress = 0
        self.animation_speed = 0.01
        self.removers = []

    def draw(self, screen):
        """ For description see super class. """
        # Background
        screen.fill('grey')
        # Board surface
        screen.blit(self.board_surface, (50, 105))
        # Player texts
        screen.blit(self.player1_text, (2010,1000))
        screen.blit(self.player2_text, (2010, 150))
        # Buttons
        for button in self.buttons:
            button.draw(screen)
        # Check if there is a game
        if not (self.game is None):
            # If a move was made animate the move
            if self.animating:
                utils.draw_animation_board_fan(screen, self.current_board, self.board_coordinates,
                                               self.move_path, self.animation_progress, self.removers)
                # Draw player rectangle
                utils.draw_player_rectangle(screen, self.player1_text,
                                            self.player2_text, self.game, 2010)
            else:
                # Draw board
                utils.draw_board(screen, self.board_coordinates, self.game)
                # If the game is over draw the game over animation
                if self.draw_game_over_animation:
                    utils.draw_game_over_rec(screen, self.game.winner.player_name, 'fan')
                else:
                    # Draw player rectangle
                    utils.draw_player_rectangle(screen, self.player1_text,
                                                self.player2_text, self.game, 2010)
                    # Draw move path
                    utils.draw_move_path(screen, self.move_path, self.board_coordinates)
                    # If illegal move is true and move_path is empty draw the illegal move rectangle
                    if self.illegal_move and (self.move_path == []):
                        utils.draw_illegal_move_rec(screen, 'fan')

    def handle_event(self, event):
        """ Passes the event to all the clickable objects on the screen. """
        # If animating is true then ignore all events
        if self.animating:
            pass
        else:
        # Check if button was pressed
            for button in self.buttons:
                button.handle_event(event)
            # Check if user clicked on a checker cell and add the cell ID to the move path. Also check if the
            # cell was already clicked to make sure no cell gets added twice to the move path
            pressed_cell_id = utils.check_if_any_cell_is_pressed(self.board_rectangles)
            if (pressed_cell_id != -1) and (not (pressed_cell_id in self.move_path)):
                self.move_path.append(pressed_cell_id)

    def update(self):
        """ Updates the game logic and makes the animation. """
        # only do something if there is a game
        if not (self.game is None):
            # check if game is over
            if self.game.game_over and (self.animating == False):
                self.draw_game_over_animation = True
            else:
                # If the current board in game is different from the current board in view a new move was made
                if self.current_board != self.game.current_board:
                    self.animating = True
                    # If animation is complete reset the variables
                    if self.animation_progress >= self.animation_horizon:
                        # If there was an ai-move was animated change the players after the animation
                        if self.ai_animating:
                            self.game.change_current_player()
                            self.ai_animating = False
                        self.animating = False
                        self.animation_horizon = 0
                        self.animation_progress = 0
                        self.current_board = self.game.current_board
                        self.move_path = []
                    else:
                        self.animating = True
                        self.animation_progress = self.animation_progress + self.animation_speed
                else:
                    self.animating = False

    def new_game(self):
        """ Callback for new game button. """
        # Reset the global variables
        self.reset_settings()
        # If player1 is an AI make the first AI-move instantly
        if self.player1.player_type in ['Random-AI', 'MCTS-AI']:
            ai_board, ai_path, ai_removers = self.player1.get_ai_move_fan(self.game, 1)
            self.game.current_board = ai_board
            self.move_path = ai_path
            self.removers = ai_removers
            self.illegal_move = False
            self.animation_horizon = len(ai_path) - 1
            self.animation_progress = 0
            self.ai_animating = True

    def login_move(self):
        """ Callback for move button. """
        # If there is a game then give the current move to the game
        if not (self.game is None):
            # Check if move is a legal. If so it updates the board and returns True,
            # if not print the illegal move rectangle
            if self.game.is_legal_continuation(self.move_path):
                self.illegal_move = False
                # since now an animation is to be made set the variables
                # the animation determines how long the animation should be running (len of moves to animate)
                self.animation_horizon = 1
                # set the animation progress to 0
                self.animation_progress = 0
                self.animating = True
                # separate the move from the removers
                move = self.move_path[:2]
                self.removers = [self.move_path[2:]]
                self.move_path = move
            else:
                self.illegal_move = True
                self.move_path = []
        else:
            pass


    def end_turn(self):
        """ Callback for done button. """
        # If there is a game and a player has already made a move than you can end your turn
        if not (self.game is None):
            if self.game.is_moved:
                # Reset the help variables
                self.game.forbidden_fields = []
                self.game.is_moved = False
                self.game.moving_piece_index = None
                self.game.change_current_player()
                self.illegal_move = False
                # now check if the next player is an AI. If so get the move and set the animation
                if ((self.game.current_player.player_type in ['Random-AI', 'MCTS-AI'])
                        and (self.game.game_over == False)):
                    # Get the turn
                    if self.game.current_player == self.player1:
                        turn = 1
                    else:
                        turn = -1
                    ai_board, ai_path, ai_removers= self.game.current_player.get_ai_move_fan(self.game, turn)
                    self.move_path = ai_path
                    self.removers = ai_removers
                    self.game.current_board = ai_board
                    # check if ai-move is a winning move
                    if not ((1 in self.game.current_board) and (-1 in self.game.current_board)):
                        self.game.game_over = True
                        if sum(self.game.current_board) > 0:
                            self.game.winner = self.player1
                        else:
                            self.game.winner = self.player2
                    self.illegal_move = False
                    self.animation_horizon = len(ai_path) - 1
                    self.animation_progress = 0
                    self.animating = True
                    self.ai_animating = True
            else:
                pass
        else:
            pass

    def help_box(self):
        """ Callback for help button. """
        self.app.active_screen = FanoronaHelpScreen(self.app, self.player1, self.player2,
                                                    self.previous_screen, self.opponent, self.game)

    def back(self):
        """ Callback for back button. """
        if self.previous_screen == 'chooseMode':
            self.app.active_screen = ChooseModeScreen(self.app, 'fan')
        else:
            self.app.active_screen = ChooseColorScreen(self.app, 'fan', self.opponent)


class FanoronaHelpScreen(Screen):
    """ This class represents the help window for the fanorona game. """

    def __init__(self, app, player1, player2, previous_screen, opponent, game):
        super().__init__(app)
        # Remember variables of the screen before
        self.player1 = player1
        self.player2 = player2
        self.previous_screen = previous_screen
        self.opponent = opponent
        self.game = game
        # Font
        self.font = pygame.font.Font(None, 30)
        # OK button
        self.ok_button = Button(
            text='OK',
            pos=(1050, 950),
            size=(400, 100),
            callback=self.ok,
            font=pygame.font.Font(None, 60)
        )
        # Text
        self.page_text = [
            Text('Rules:',
                 True, 'red', (800,150), self.font),
            Text('-> Red begins',
                 True, 'black', (800, 200), self.font),
            Text('-> You have to move every round',
                 True, 'black', (800, 250), self.font),
            Text('-> You can only move along a black line to the next free node',
                 True, 'black', (800, 300), self.font),
            Text('-> You can capture a piece by moving towards it or away from it, but not both',
                 True, 'black', (800, 350), self.font),
            Text('-> All the enemy pieces in this line up to the next free node will then be removed',
                 True, 'black', (800, 400), self.font),
            Text('-> You have to capture a piece if possible',
                 True, 'black', (800, 450), self.font),
            Text('-> You can go on capturing if you leave the line and move to a node you didn\'t  visit before',
                 True, 'black', (800, 500), self.font),
            Text('-> You win if you capture all the enemy pieces ',
                 True, 'black', (800, 550), self.font),
            Text('How to play:',
                 True, 'red', (800, 600), self.font),
            Text('1. Click on the piece you want to move',
                 True, 'black', (800, 650), self.font),
            Text('2. Click on the target field',
                 True, 'black', (800, 700), self.font),
            Text('3. Click on the pieces you want to remove',
                 True, 'black', (800, 750), self.font),
            Text('4. Click the move button to execute the move',
                 True, 'black', (800, 800), self.font),
            Text('5. You can go on capturing according to the rules. If you are done click the done button '
                 'to end your turn',
                 True, 'black', (800, 850), self.font),
        ]

    def draw(self, screen):
        """ For description see super class. """
        # Background
        screen.fill('grey')
        # Buttons
        self.ok_button.draw(screen)
        # Text
        for text in self.page_text:
            text.draw(screen)

    def handle_event(self, event):
        """ Passes the event to all the clickable objects on the screen. """
        # Button
        self.ok_button.handle_event(event)

    def ok(self):
        """ Callback function for ok button. """
        self.app.active_screen = FanScreen(self.app, self.player1, self.player2, self.previous_screen, self.opponent,
                                           self.game)