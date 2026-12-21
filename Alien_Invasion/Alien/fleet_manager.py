from .FleetPatterns.standard_pattern import Standard_Pattern
from .FleetPatterns.triangle_pattern import Triangle_Pattern
from .FleetPatterns.inverse_triangle_pattern import Inverse_Triangle_Pattern


class Fleet_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.alien_manager = ai_game.alien_manager
        self.settings = ai_game.settings
        self.screen_settings = self.settings.screen_settings
        self.standard_pattern = Standard_Pattern(self.game)
        self.triangle_pattern = Triangle_Pattern(self.game)
        self.inverse_trianle = Inverse_Triangle_Pattern(self.game)


    def create_fleet(self):
        self.triangle_pattern.generate()