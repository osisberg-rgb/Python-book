import pygame
from pygame.sprite import Sprite


class PowerUp(Sprite):

    def __init__(self, ai_game, image, duration):
        super().__init__()
        self.screen = ai_game.screen

        self.image = self.get_image(image)
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.settings = ai_game.settings

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.duration = duration
        self.start_time = pygame.time.get_ticks()

    def get_image(self, image):
        return pygame.image.load(image)

    def timer(self):
        if self.duration >= pygame.time.get_ticks() - self.start_time:
            return True
        return False