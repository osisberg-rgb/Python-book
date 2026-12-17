from .alien_manager import Alien_Manager
from .alien import Alien
from .FleetPatterns import standard_pattern

class Fleet_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.alien_manager = ai_game.alien_manager
        self.settings = ai_game.settings
        self.screen_settings = self.settings.screen_settings


    def create_fleet(self):

        alien = Alien(self.game)
        alien_witdth, alien_height = alien.rect.size

        current_x, current_y = alien_witdth, alien_height
        while current_y < (self.screen_settings.screen_height - 3 * alien_height):
            while current_x < (self.screen_settings.screen_width - 2 * alien_witdth):
                self.alien_manager.create_alien(current_x, current_y)
                current_x += 2 * alien_witdth

            current_x = alien_witdth
            current_y += 2 * alien_height
