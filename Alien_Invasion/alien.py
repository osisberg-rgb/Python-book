import pygame
from pygame.sprite import Sprite


class Alien(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen

        self.image = pygame.image.load('Alien_Invasion/images/alienship.bmp')
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.go_right = True
        self.go_left = False
        self.settings = ai_game.settings

        self.x = float(self.rect.x)


    def update(self):
        if self.go_right == True:
            self.x += self.settings.alien_speed
            self.rect.x = self.x
            if self.rect.right >= self.settings.screen_width:
                self.go_right = False
                self.go_left = True

        elif self.go_left == True:
            self.x -= self.settings.alien_speed
            self.rect.x = self.x
            if self.rect.left <= 0:
                self.go_right = True
                self.go_left = False