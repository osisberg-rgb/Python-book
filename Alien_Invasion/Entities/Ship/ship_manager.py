import pygame
from time import sleep

class Ship_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.stats = ai_game.stats
        self.bullet_manager = ai_game.bullet_manager
        self.power_up_manager = ai_game.power_up_manager
        self.alien_manager = ai_game.alien_manager
        self.fleet_manager = ai_game.fleet_manager
        self.ship = ai_game.ship

    def _ship_hit(self):

        if self.stats.ship_left >= 1:
            self.stats.ship_left -= 1
            self.bullet_manager.reset()
            self.power_up_manager.reset()
            self.alien_manager.reset()
            self.fleet_manager.create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else: 
            self.game.game_active = False
            pygame.mouse.set_visible(True)

    def update(self):
        self.ship.update()

    def draw(self):
        self.ship.blitme()

    def reset(self):
        self.ship.center_ship()