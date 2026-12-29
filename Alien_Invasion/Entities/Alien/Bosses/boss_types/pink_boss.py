
from Entities.Alien.Bosses.boss import Boss

class Pink_Boss(Boss):

    def __init__(self, ai_game):
        super().__init__(ai_game, 
                         100, 
                         ["Entities/Alien/Bosses/Boss_images/Pink_images/pink_boss_1.bmp",
                          "Entities/Alien/Bosses/Boss_images/Pink_images/pink_boss_2.bmp",
                          "Entities/Alien/Bosses/Boss_images/Pink_images/pink_boss_3.bmp",
                          "Entities/Alien/Bosses/Boss_images/Pink_images/pink_boss_4.bmp",
                          "Entities/Alien/Bosses/Boss_images/Pink_images/pink_boss_5.bmp"], 
                         1500,
                         5)
        self.spawn_interval = 8000
        self.enemies_per_spawn = 4
        self.speed = 3
        
        