import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    def __init__(self, ai_game, image, size, rotation):

        super().__init__()
        self.screen = ai_game.screen
        self.bullet_settings = ai_game.settings.bullet_settings

        #'Entities/Bullet/bullet_images/bullet.bmp'
        self.image = pygame.image.load(image)
        self.image = pygame.transform.rotate(self.image, rotation)
        self.image = pygame.transform.scale(self.image, size)


        self.screen_rect = ai_game.screen.get_rect()

        self.rect = self.image.get_rect()



    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        pass

    def is_off_screen(self):
        return self.rect.bottom <= 0