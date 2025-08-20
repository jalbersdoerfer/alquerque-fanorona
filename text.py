import pygame

class Text:
    """ This is the default class for text . """

    def __init__(self, text, antialias, color, position, font):
        self.position = position
        self.font = font
        self.text = self.font.render(text, antialias, color)

    def draw(self, surface):
        """ Draw the text. """
        surface.blit(self.text, self.position)