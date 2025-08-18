import pygame
from screen import Screen
from button import Button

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
                callback=self.quit_game,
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
        print('alquerque chosen')
        # spaeter: self.app.active_screen = AlquerqueChooseModeScreen(self.app)

    def choose_fanorona(self):
        """ Callback for fanorona button. """
        print('fanorona chosen')

    def quit_game(self):
        """ Callback for quit button. """
        pygame.quit()
        exit()