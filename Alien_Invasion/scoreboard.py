import pygame.font
from pathlib import Path
import json

class Scoreboard:

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.screen_settings = ai_game.settings.screen_settings
        self.stats = ai_game.stats


        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        self.prep_score()
        self.prep_high_score()
        self.prep_level()

    def prep_score(self):
        self.font = pygame.font.SysFont(None, 48)
        score_str = str(self.stats.score)
        self.score_image = self.font.render(score_str, True,
                                            self.text_color, self.screen_settings.bg_color)

        self.score_rect = self.score_image.get_rect()
        self.score_rect.centerx = self.screen_rect.centerx
        self.score_rect.top = self.score_rect.top + 10
        

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)

    def prep_high_score(self):
        self.font = pygame.font.SysFont(None, 20)
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"High score: {high_score}"
        self.high_score_image = self.font.render(high_score_str, True,
                                                 self.text_color, self.screen_settings.bg_color)

        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.right = self.screen_rect.right - 20
        self.high_score_rect.top = 800

    def check_high_score(self):
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

            path = Path('high_score.json')
            content = json.dumps(self.stats.high_score)
            path.write_text(content)


    def prep_level(self):
        self.font = pygame.font.SysFont(None, 48)
        level = str(self.stats.level)
        level_str = f"Level: {level}"
        self.level_image = self.font.render(level_str, True,
                                            self.text_color, self.screen_settings.bg_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.screen_rect.right - 20
        self.level_rect.top = 10

    def show_level(self):
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.level_image, self.level_rect)

    