from Entities.Alien.alien import Alien
import pygame
import random
from Entities.Alien.Normal_Alien.alien_types.basic_alien import Basic_alien
from Entities.Alien.Normal_Alien.alien_types.medium_alien import Medium_alien
from Entities.Alien.Normal_Alien.alien_types.heavy_alien import Heavy_alien


class Alien_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.settings = ai_game.settings
        self.ship = ai_game.ship
        self.aliens = pygame.sprite.Group()
        self.alien_settings = self.settings.alien_settings
        self.screen_settings = ai_game.settings.screen_settings
        self.screen = ai_game.screen

    
    def update(self):
        self.check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.game.ship, self.aliens):
            return self.game.ship_manager.ship_hit()


        self.check_alien_bottom()


    def draw(self):
        self.aliens.draw(self.screen) 


    def reset(self):
        self.aliens.empty()


    def is_empty(self):
        return len(self.aliens) == 0
#, Medium_alien, Heavy_alien
    def create_alien(self, x_postion, y_position):
        alien_type = random.choice([Basic_alien])
        new_alien = alien_type(self.game)
        new_alien.x = x_postion
        new_alien.rect.x = x_postion
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self.change_fleet_direction()
                break

    def change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.alien_settings.fleet_drop_speed
        self.alien_settings.fleet_direction *= -1


    def check_alien_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.screen_settings.screen_height:
                self.game.ship_manager.ship_hit()
                break