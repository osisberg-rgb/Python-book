import pygame
from pygame.sprite import Sprite


class Alien(Sprite):

    def __init__(self, ai_game, health, image, points):
        super().__init__()
        self.screen = ai_game.screen

        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.health = health
        self.max_health = health
        self.points = points

        self.alien_settings = ai_game.settings.alien_settings

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)


    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)


    def update(self):
        self.x += self.alien_settings.alien_speed * self.alien_settings.fleet_direction
        self.rect.x = self.x


    def take_damage(self):
        self.health -= 1
        if not self.is_dead():
            self.update_image()

    def update_image(self):
        pass

    def is_dead(self):
        if self.health == 0:
            return True
        else:
            return False
        
