import pygame
from pygame.sprite import Sprite


class SpeedBoost(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen

        self.image = pygame.image.load('Alien_Invasion/images/speedboost.bmp')
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.settings = ai_game.settings

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)


    def update(self):
        self.y += self.settings.power_up_speed
        self.rect.y = self.y
    