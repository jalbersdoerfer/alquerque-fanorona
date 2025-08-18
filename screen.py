import pygame
from button import Button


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
        print('You chose human')

    def choose_random(self):
        """ Callback for choose_random button. """
        print('You chose random')

    def choose_mcts(self):
        """ Callback for mcts_button."""
        print('You chose mcts')

    def choose_back(self):
        """ Callback for back button. """
        self.app.active_screen = MainMenuScreen(self.app)
