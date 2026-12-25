import pygame.font
from Settings.ship_settings import Ship_Settings

class Lives: 

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.stats = ai_game.stats
        self.image = pygame.image.load("images/extraHeart.bmp")
        self.image = pygame.transform.scale(self.image, (30, 30))



    def draw(self):
        for i in range(self.stats.ship_left):
            x = 10 + i * (self.image.get_width() + 5)
            self.screen.blit(self.image, (x, 10))

