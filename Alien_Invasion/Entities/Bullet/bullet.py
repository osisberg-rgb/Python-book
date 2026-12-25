import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    def __init__(self, ai_game):

        super().__init__()
        self.screen = ai_game.screen
        self.bullet_settings = ai_game.settings.bullet_settings

        self.image = pygame.image.load('Entities/Bullet/bullet_images/bullet.bmp')
        self.image = pygame.transform.rotate(self.image, 90)
        self.image = pygame.transform.scale(self.image, (60, 60))


        self.screen_rect = ai_game.screen.get_rect()

        self.rect = self.image.get_rect()

        self.rect.midbottom = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)


    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        self.y -= self.bullet_settings.bullet_speed
        self.rect.y = self.y

    def is_off_screen(self):
        return self.rect.bottom <= 0