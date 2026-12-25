
from .FleetPattern import FleetPattern

class Diamond_Pattern(FleetPattern):

    def __init__(self, ai_game):
        super().__init__(
            ai_game
        )



    def generate(self):
        current_y = self.alien_height
        spacing = 2 * self.alien_witdth

        for row in range(5):
            if row < 3:
                aliens_in_row = 2 * row + 1
            else:
                aliens_in_row = 2 * -row + 9
            row_width = (aliens_in_row - 1) * spacing + self.alien_witdth

            current_x = (self.screen_settings.screen_width - row_width) / 2

            for column in range(aliens_in_row):
                self.alien_manager.create_alien(current_x, current_y)
                current_x += spacing

            current_y += 2 * self.alien_height