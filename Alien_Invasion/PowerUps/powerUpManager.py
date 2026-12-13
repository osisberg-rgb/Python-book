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

    def _check_collisions(self):
        collisions = pygame.sprite.spritecollide(self.ship, self.power_ups, True)

        for collision in collisions:
            power_up_type = type(collision)
            if power_up_type in self.active_power_ups:
                self.active_power_ups[power_up_type].start_timer()
            collision.activate()
            collision.start_timer()
            self.active_power_ups[power_up_type] = collision

