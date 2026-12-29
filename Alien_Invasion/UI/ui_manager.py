
class UI_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.sb = ai_game.sb
        self.lives_shown = ai_game.lives_shown
        self.play_button = ai_game.play_button
        self.boss_health_bar = ai_game.boss_health_bar

    def draw(self):
        self.sb.show_score()
        self.sb.show_level()
        self.lives_shown.draw()
        self.boss_health_bar.draw()
        if not self.game.game_active:
            self.play_button.draw_button()
