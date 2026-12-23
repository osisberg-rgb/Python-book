import pygame
from pygame.sprite import Sprite


class Basic_alien(Sprite):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            1,
            "Alien/images/Green_Ship/shipGreen.bmp",
            20
        )
