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

        self.duration = 5000
        self.start_time = pygame.time.get_ticks()
        self.speed_boost_active = False



    def update(self):
        self.y += self.settings.power_up_speed
        self.rect.y = self.y

    def activate(self):
        if self.speed_boost_active:
            self.settings.ship_speed *= 1.5
            if pygame.time.get_ticks() - self.start_time >= 2000:
                self.settings.ship_speed /= 1.5
                self.speed_boost_active = False
