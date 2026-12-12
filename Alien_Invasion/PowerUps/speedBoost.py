import pygame
from pygame.sprite import Sprite
from powerUp import PowerUp

class SpeedBoost(PowerUp):

    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            "Alien_Invasion/images/speedboost.bmp", 
            5000
        )



    def update(self):
        self.y += self.settings.power_up_speed
        self.rect.y = self.y

    def activate(self):
        if self.speed_boost_active:
            self.settings.ship_speed *= 1.5
            if pygame.time.get_ticks() - self.start_time >= 2000:
                self.settings.ship_speed /= 1.5
                self.speed_boost_active = False
