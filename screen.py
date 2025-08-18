import game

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