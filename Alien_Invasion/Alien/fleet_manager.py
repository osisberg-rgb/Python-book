from .alien_manager import Alien_Manager
from .alien import Alien
from .FleetPatterns.standard_pattern import Standard_Pattern

class Fleet_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.alien_manager = ai_game.alien_manager
        self.settings = ai_game.settings
        self.screen_settings = self.settings.screen_settings
        self.standard_pattern = Standard_Pattern(self.game)


    def create_fleet(self):
        self.standard_pattern.generate()