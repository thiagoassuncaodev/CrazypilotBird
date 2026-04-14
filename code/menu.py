import pygame.image
from pygame import Surface, Rect
from pygame.font import Font
from code.const import WIN_WIDTH,WIN_HEIGHT, MENU_OPTION, COLOR_WHITE,COLOR_GREEN,COLOR_BROWN



class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/bgMenu.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load('./assets/menu.mp3')
        pygame.mixer_music.play(-1)

        while True:
            self.window.blit(source=self.surf,dest=self.rect)
            self.menu_text(100,"CRAZY BIRD",COLOR_BROWN , ((WIN_WIDTH / 2), 130))
            self.menu_text(100,"PILOT", COLOR_BROWN, ((WIN_WIDTH / 2), 200))
            self.menu_text(40,"Press SPACE to jump",COLOR_WHITE,((250),630))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(50,MENU_OPTION[i], COLOR_GREEN, ((WIN_WIDTH / 2), 320 + 40 * i))
                else:
                    self.menu_text(50,MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH / 2), 320 + 40 * i))

            for event in pygame.event.get():
               if event.type == pygame.QUIT:
                   pygame.quit()
                   quit()
               if event.type == pygame.KEYDOWN:
                   if event.key == pygame.K_DOWN:
                       if menu_option < len(MENU_OPTION) - 1:
                           menu_option += 1
                       else:
                           menu_option = 0 
                
                   if event.key == pygame.K_UP:
                       if menu_option > 0:
                           menu_option -= 1
                       else:
                           menu_option = len(MENU_OPTION) - 1
                   if event.key == pygame.K_RETURN:
                       return MENU_OPTION[menu_option]
            pygame.display.flip()

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont("Lucida Sans Typewriter", text_size)

        outline_color = (0, 0, 0)  
        outline_size = 2  

        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)

        for dx in range(-outline_size, outline_size + 1):
            for dy in range(-outline_size, outline_size + 1):
                if dx != 0 or dy != 0:
                    outline_surf = text_font.render(text, True, outline_color)
                    outline_rect = outline_surf.get_rect(center=(text_center_pos[0] + dx, text_center_pos[1] + dy))
                self.window.blit(outline_surf, outline_rect)
                self.window.blit(text_surf, text_rect)
