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
        self.start_time = None

    def get_image(self, image):
        return pygame.image.load(image)

    def update(self):
        self.y += 1.5
        self.rect.y = self.y
    

    def is_expired(self):
        if self.start_time == None:
            return False
        
        if self.duration <= pygame.time.get_ticks() - self.start_time:
            return True
        else:
            return False

    def start_timer(self):
        self.start_time = pygame.time.get_ticks()