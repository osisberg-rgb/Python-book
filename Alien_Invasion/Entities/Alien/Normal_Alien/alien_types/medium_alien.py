import pygame
from Entities.Alien.alien import Alien


class Medium_alien(Alien):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            2,
            "Entities/Alien/Normal_Alien/Alien_images/Green_Ship/green_intact.bmp",
            50
        )

    def update_image(self):
        if self.health == 1:
            self.image = pygame.image.load(
                "Entities/Alien/Normal_Alien/Alien_images/Green_Ship/green_critical.bmp"
            )
        self.image = pygame.transform.scale(self.image, (90, 90))
            
        