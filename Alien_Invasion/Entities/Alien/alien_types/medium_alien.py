import pygame
from Entities.Alien.alien import Alien


class Medium_alien(Alien):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            2,
            "Entities/Alien/Alien_images/Green_Ship/shipGreen.bmp",
            50
        )

    def update_image(self):
        if self.health == 1:
            self.image = pygame.image.load(
                "Entities/Alien/Alien_images/Green_Ship/shipGreen_damage2.bmp"
            )
        self.image = pygame.transform.scale(self.image, (60, 60))
            
        