import pygame

class Screen_Settings():
    def __init__(self):
        self.screen_width, self.screen_height = pygame.display.get_desktop_sizes()[0]
        self.bg_image = pygame.image.load("images/background.bmp")
        self.bg_image = pygame.transform.scale(
            self.bg_image,
            (self.screen_width, self.screen_height)
        )
