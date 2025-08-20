import pygame
from button import Button
from player import Player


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
        player1 = Player('Human')
        player2 = Player('Human')
        self.app.active_screen = AlqScreen(self.app, player1, player2, 'chooseMode', 'human')

    def choose_random(self):
        """ Callback for choose_random button. """
        self.app.active_screen = ChooseColorScreen(self.app, self.selected_game, 'random')

    def choose_mcts(self):
        """ Callback for mcts_button."""
        self.app.active_screen = ChooseColorScreen(self.app, self.selected_game, 'mcts')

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
        pass

    def choose_black(self):
        """ Callback for choose black button. """
        pass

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
        # Board surface
        self.board_surface = pygame.image.load('./pictures/AlquerqueBoard.png').convert_alpha()
        # Player texts
        self.player1_text = self.font.render('P1: ' + player1.player_type, True, 'black')
        self.player1_text_rect = self.player1_text.get_rect(center=(1200, 1000))
        self.player2_text = self.font.render('P2: ' + player2.player_type, True , 'black')
        self.player2_text_rect = self.player2_text.get_rect(center=(1200, 150))
        # Buttons
        self.buttons = [
            Button(
                text='new game',
                pos=(1200, 700),
                size=(440, 100),
                callback=self.new_game,
                font=pygame.font.Font(None, 60),
            ),
            Button(
                text='move',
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
        # Help box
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

    def handle_event(self, event):
        """ Passes the event to all the clickable objects on the screen. """
        # Buttons
        for button in self.buttons:
            button.handle_event(event)

    def new_game(self):
        """ Callback for new game button. """
        pass

    def login_move(self):
        """ Callback for move button. """
        pass

    def back(self):
        """ Callback for back button. """
        if self.previous_screen == 'chooseMode':
            self.app.active_screen = ChooseModeScreen(self.app, 'alq')
        else:
            self.app.active_screen = ChooseColorScreen(self.app, 'alq', self.opponent)

