import pygame

class Button:
    """ This is the default class for the buttons used in this project. """

    def __init__(self, text, pos, size, callback, font, bg_color='lightgray', text_color='black'):
        self.text = text
        self.pos = pos      # (x,y) top left position of the button
        self.size = size    # (width, height)
        self.callback = callback # callback function to call when button is clicked
        self.font = font
        self.bg_color = bg_color
        self.text_color = text_color
        self.rect = pygame.Rect(pos, size)
        # Pre-render text surface
        self.text_surf = self.font.render(self.text, True, self.text_color)
        self.text_rect = self.text_surf.get_rect(center=self.rect.center)

    def handle_event(self, event):
        """ Handle the event if the button was clicked. If the event is a left-click and the mouse is
        inside the rectangle -> call the callback function. """
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()

    def draw(self, surface):
        """ Draw the button rectangle + text """
        pygame.draw.rect(surface, self.bg_color, self.rect)
        surface.blit(self.text_surf, self.text_rect)