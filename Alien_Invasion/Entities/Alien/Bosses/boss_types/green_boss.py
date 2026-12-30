from Entities.Bullet.boss_bullets.green_boss_bullet import Green_Boss_Bullet
from Entities.Alien.Bosses.boss import Boss

class Green_Boss(Boss):

    def __init__(self, ai_game):
        super().__init__(ai_game, 
                         100, 
                         ["Entities/Alien/Bosses/Boss_images/Green_images/green_boss_1.bmp",
                          "Entities/Alien/Bosses/Boss_images/Green_images/green_boss_2.bmp",
                          "Entities/Alien/Bosses/Boss_images/Green_images/green_boss_3.bmp",
                          "Entities/Alien/Bosses/Boss_images/Green_images/green_boss_4.bmp",
                          "Entities/Alien/Bosses/Boss_images/Green_images/green_boss_5.bmp"], 
                         1000,
                         3)
        self.spawn_interval = 8000
        self.enemies_per_spawn = 3
        self.speed = 2
        self.bullet_spread = 2
        self.bullet_speed = 4

    def attack(self):
        velocities = [-self.bullet_spread, 0, self.bullet_spread]

        for velocity_x in velocities:
            new_bullet = Green_Boss_Bullet(
                self.game, self, velocity_x, self.bullet_speed
            )

            self.game.bullet_manager.alien_bullets.add(new_bullet)
