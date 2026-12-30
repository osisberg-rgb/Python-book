import pygame
from Entities.Bullet.boss_bullets.boss_bullet import Boss_Bullet



class Green_Boss_Bullet(Boss_Bullet):

    def __init__(self, ai_game, boss, velocity_x, velocity_y):
        super().__init__(
            ai_game,
            boss,
            "Entities/Bullet/boss_bullets/boss_bullet_images/green_plasma.bmp",
            (80, 80),
            0,
            velocity_x,
            velocity_y
        )
        self.boss_bullet = pygame.sprite.Group

