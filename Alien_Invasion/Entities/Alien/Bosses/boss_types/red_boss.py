
from Entities.Alien.Bosses.boss import Boss

class Red_Boss(Boss):

    def __init__(self, ai_game):
        super().__init__(ai_game, 
                         100, 
                         ["Entities/Alien/Bosses/Boss_images/Red_images/red_boss_1.bmp",
                          "Entities/Alien/Bosses/Boss_images/Red_images/red_boss_2.bmp",
                          "Entities/Alien/Bosses/Boss_images/Red_images/red_boss_3.bmp",
                          "Entities/Alien/Bosses/Boss_images/Red_images/red_boss_4.bmp",
                          "Entities/Alien/Bosses/Boss_images/Red_images/red_boss_5.bmp"], 
                         2000,
                         10)
        self.spawn_interval = 6000
        self.enemies_per_spawn = 4
        self.speed = 4
        