import pygame
from speedBoost import SpeedBoost


class PowerUpManager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.ship = self.game.ship
        self.screen = self.game.screen
        self.settings = self.game.settings
        self.power_ups = pygame.sprite.Group()
        self.active_power_ups = {}


    def spawn(self, collisions):
        for aliens in collisions.values():
            for alien in aliens:
                new_power_up = SpeedBoost(self.game)
                new_power_up.rect.center = alien.rect.center

                new_power_up.x = float(new_power_up.rect.x)
                new_power_up.y = float(new_power_up.rect.y)

                self.power_ups.add(new_power_up)
