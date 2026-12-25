
from .FleetPattern import FleetPattern

class Standard_Pattern(FleetPattern):

    def __init__(self, ai_game):
        super().__init__(
            ai_game
        )



    def generate(self):
        current_x, current_y = self.alien_witdth, self.alien_height
        while current_y < (self.screen_settings.screen_height - 3 * self.alien_height):
            while current_x < (self.screen_settings.screen_width - 2 * self.alien_witdth):
                self.alien_manager.create_alien(current_x, current_y)
                current_x += 2 * self.alien_witdth

            current_x = self.alien_witdth
            current_y += 2 * self.alien_height
