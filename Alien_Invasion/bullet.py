import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    def __init__(self, ai_game):

        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load('Alien_Invasion/images/bullet.bmp')
        self.image = pygame.transform.scale(self.image, (10, 10))


        self.screen_rect = ai_game.screen.get_rect()

        self.rect = self.image.get_rect()

        self.rect.midbottom = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

        #Settings 
        self.settings = ai_game.settings

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        self.y -= 5
        self.rect.y = self.y

    def is_off_screen(self):
        return self.rect.bottom <= 0