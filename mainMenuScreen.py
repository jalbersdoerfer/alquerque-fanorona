from screen import Screen
import pygame

class MainMenuScreen(Screen):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.Font(None, 120)
        self.text = self.font.render('Choose your game!', True, 'black')
        self.text_rect = self.text.get_rect(center=(1250, 200))

    def handle_event(self, event):
        """ For description see super class. """
        pass

    def draw(self, screen):
        """ For description see super class."""

        # Background
        screen.fill('grey')

        # Menu text
        screen.blit(self.text, self.text_rect)