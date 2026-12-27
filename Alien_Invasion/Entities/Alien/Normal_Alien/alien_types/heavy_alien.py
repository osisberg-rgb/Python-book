import pygame
from Entities.Alien.alien import Alien


class Heavy_alien(Alien):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            3,
            "Entities/Alien/Normal_Alien/Alien_images/red_ship/bomber_intact.bmp",
            50
        )

    def update_image(self):
        if self.health == 2:
            self.image = pygame.image.load(
                "Entities/Alien/Normal_Alien/Alien_images/red_ship/bomber_damaged.bmp"
            )
        if self.health == 1:
            self.image = pygame.image.load(
                "Entities/Alien/Normal_Alien/Alien_images/red_ship/bomber_critical.bmp"
            )
        self.image = pygame.transform.scale(self.image, (90, 90))
            
        