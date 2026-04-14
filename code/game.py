import pygame

from code.const import WIN_WIDTH,WIN_HEIGHT,MENU_OPTION
from code.play import Play
from code.menu import Menu

class Game:
    def __init__(self):
        self.window = None
        pygame.init()
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT)) 

    def run(self):

        while True:
            menu = Menu(self.window)
            menu_return = menu.run()
            print(menu_return)

            if menu_return in [MENU_OPTION[0], MENU_OPTION[1]]:
                play = Play(self.window)
                play.run()

            elif menu_return == MENU_OPTION[2]:
                pygame.quit()
                quit()