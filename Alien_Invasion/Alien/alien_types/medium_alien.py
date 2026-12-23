import pygame
from pygame.sprite import Sprite


class Medium_alien(Sprite):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            3,
            "Alien/images/Green_Ship/shipGreen.bmp",
            20
        )

    def update_image(self):

        if self.health == 2:
            self.image = pygame.image.load(
                "Alien/images/Green_Ship/shipGreen_damage1.bmp"
            )
        elif self.health == 1:
            self.image = pygame.image.load(
                "Alien/images/Green_Ship/shipGreen_damage2.bmp"
            )
            
        