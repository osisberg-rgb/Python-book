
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
        