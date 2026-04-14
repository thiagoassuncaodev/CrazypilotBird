import pygame,random
from pygame.locals import *
from code.const import WIN_HEIGHT,WIN_WIDTH,SPEED,GRAVITY,GAME_SPEED,GROUND_WIDTH,GROUND_HEIGHT,TRUNK_WIDTH,TRUNK_HEIGTH,TRUNK_GAP,DISTANCIA_TRONCOS


class Play:

    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/bgGame.png')

        self.bird_group = pygame.sprite.Group()
        self.bird = Bird()
        self.bird_group.add(self.bird)
        self.ground_group = pygame.sprite.Group()
        for i in range(2):
            self.ground = Ground(GROUND_WIDTH  * i )
            self.ground_group.add(self.ground)
        self.trunk_group = pygame.sprite.Group()
        for i in range(5):
            trunks = get_randow_trunk(WIN_WIDTH + i * DISTANCIA_TRONCOS)
            self.trunk_group.add(trunks[0])
            self.trunk_group.add(trunks[1])

        self.clock = pygame.time.Clock()

    def run(self):
        pygame.mixer_music.load('./assets/musica.mp3')
        pygame.mixer_music.play(-1)
        running = True

        while running:
            self.clock.tick(30)
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        self.bird.bump()
            self.window.blit(self.surf,(0,0))

            if  is_off_screen(self.ground_group.sprites()[0]):
                self.ground_group.remove(self.ground_group.sprites()[0])

                self.new_ground = Ground(GROUND_WIDTH - 20)
                self.ground_group.add(self.new_ground)

            

            if is_off_screen(self.trunk_group.sprites()[0]):
                self.trunk_group.remove(self.trunk_group.sprites()[0])
                self.trunk_group.remove(self.trunk_group.sprites()[0])

                ultimo_tronco = self.trunk_group.sprites()[-1]

                novo_x = ultimo_tronco.rect.x + DISTANCIA_TRONCOS

                trunks = get_randow_trunk(novo_x)

                self.trunk_group.add(trunks[0])
                self.trunk_group.add(trunks[1])

            self.bird_group.update()
            self.ground_group.update()
            self.trunk_group.update()

            self.bird_group.draw(self.window)
            self.trunk_group.draw(self.window)
            self.ground_group.draw(self.window)

            if (pygame.sprite.groupcollide(self.bird_group, self.ground_group, False, False,pygame.sprite.collide_mask) or
                pygame.sprite.groupcollide(self.bird_group, self.trunk_group, False, False,pygame.sprite.collide_mask)):
        
                running = False
            pygame.display.update()


class Bird(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)

        self.images = [pygame.image.load('./assets/aviao1.png').convert_alpha(),
                       pygame.image.load('./assets/aviao2.png').convert_alpha(),
                       pygame.image.load('./assets/aviao3.png').convert_alpha(),
                       pygame.image.load('./assets/aviao4.png').convert_alpha(),
                       pygame.image.load('./assets/aviao5.png').convert_alpha(),
                       pygame.image.load('./assets/aviao6.png').convert_alpha()]
        self.speed = SPEED
        self.current_image = 0
        
        self.image = pygame.image.load('./assets/aviao1.png').convert_alpha()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect[0] = WIN_WIDTH / 8
        self.rect[1] = WIN_HEIGHT / 4

    def update(self):
        self.current_image = (self.current_image + 1) % 6
        self.image = self.images [self.current_image]

        self.speed += GRAVITY

        self.rect[1] += self.speed

    def bump(self):
        self.speed = -SPEED

class Trunk (pygame.sprite.Sprite):
    def __init__(self,inverted, xpos,ysize):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('./assets/tronco.png').convert_alpha()
        self.image = pygame.transform.scale(self.image,(TRUNK_WIDTH,TRUNK_HEIGTH))

        self.rect = self.image.get_rect()
        self.rect[0]=xpos
        

        if inverted:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect[1] =  - (self.rect[3] - ysize)
        else:
            self.rect[1] = WIN_HEIGHT - ysize
        
        self.mask  =pygame.mask.from_surface(self.image)
    def update(self):
        self.rect[0] -= GAME_SPEED

class Ground(pygame.sprite.Sprite):

    def __init__(self, xpos):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load('./assets/ground2.png').convert_alpha()
        self.image = pygame.transform.scale(self.image,(GROUND_WIDTH,GROUND_HEIGHT))

        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect[0]  = xpos
        self.rect[1]= WIN_HEIGHT - GROUND_HEIGHT

    def update (self):
        self.rect[0] -= GAME_SPEED


def is_off_screen(sprite):
    return sprite.rect[0] < -(sprite.rect[2])

def get_randow_trunk(xpos):
    size = random.randint(100,500)
    trunk = Trunk(False,xpos,size)
    trunk_invert =Trunk(True,xpos,WIN_HEIGHT - size - TRUNK_GAP)
    return(trunk,trunk_invert)