from Alien.alien import Alien

class FleetPattern():

    def __init__(self, ai_game):
        self.game = ai_game
        self.screen_settings = ai_game.settings.screen_settings
        self.alien_manager = ai_game.alien_manager

        alien = Alien(self.game)

        self.alien_witdth, self.alien_height = self.alien.rect.size

    def generate(self):
        raise NotImplementedError("Subclasses must implement generate()")