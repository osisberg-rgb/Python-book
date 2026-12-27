from Entities.Alien.Bosses.boss_types.green_boss import Green_Boss
from Entities.Alien.Bosses.boss_types.pink_boss import Pink_Boss
from Entities.Alien.Bosses.boss_types.red_boss import Red_Boss


class Boss_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.screen = ai_game.screen
        self.boss = None

    def spawn_boss(self, level):

        match level:
            case 5:
                new_boss = Green_Boss(self.game)
            case 10:
                new_boss = Pink_Boss(self.game)
            case 15:
                new_boss = Red_Boss(self.game)
            case _:
                return

        self.boss = new_boss

    def spawn_reinforcements(self):
        pass

    def _check_spawn_timer(self):
        pass

    def update(self):
        if self.boss is not None:
            self.boss.update()

    def draw(self):
        if self.boss is not None:
            self.screen.blit(self.boss.image, self.boss.rect)

    def reset(self):
        self.boss = None

    def is_defeated(self):
        return self.boss is not None and self.boss.is_dead()

    def is_active(self):
        return self.boss is not None