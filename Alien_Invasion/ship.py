import pygame


from bullet import Bullet

class Ship:

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load('Alien_Invasion//images/spaceship.bmp')
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.rect = self.image.get_rect()

        #Settings 
        self.ship_settings = ai_game.settings.ship_settings

        self.rect.midbottom = self.screen_rect.midbottom

        #Store Float
        self.x = float(self.rect.x)
        self.y = float (self.rect.y)

        self.movement_right = False
        self.movement_left = False


    def blitme(self):
        self.screen.blit(self.image, self.rect)


    def update(self):
        if self.movement_right == True and self.x < self.screen_rect.right - self.rect.width:
            self.x += self.settings.get_ship_speed()

        if self.movement_left == True and self.x > self.screen_rect.left:
            self.x -= self.settings.get_ship_speed()

        self.rect.x = self.x
        self.rect.y = self.y

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
