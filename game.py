import pygame
import mainMenuScreen

class GameApp:
    """ This class initiates pygame and handles active screens and the game loop """

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((2500,1200))
        pygame.display.set_caption('Alquerque/Fanorona')
        # The visible screen gets stored in this variable. The starting screen is the main screen
        self.active_screen = mainMenuScreen.MainMenuScreen(self)

    def run(self):
        """ The main game loop. Runs as long as the program is open. """
        while True:

            # 1. Handle events
            for event in pygame.event.get():
                # If window gets closed -> end pygame and leaf the loop
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

                # Otherwise give the event to the current screen
                self.active_screen.handle_event(event)

            # 2. Update logic
            self.active_screen.update()

            # 3. Draw everything new on the screen
            self.active_screen.draw(self.screen)

            # show screen
            pygame.display.update()

            # max 60 fps
            self.clock.tick(60)