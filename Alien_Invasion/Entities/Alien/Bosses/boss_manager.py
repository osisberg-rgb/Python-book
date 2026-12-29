from Entities.Alien.Bosses.boss_types.green_boss import Green_Boss
from Entities.Alien.Bosses.boss_types.pink_boss import Pink_Boss
from Entities.Alien.Bosses.boss_types.red_boss import Red_Boss
import random 
import pygame

class Boss_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.screen = ai_game.screen
        self.boss = None
        self.last_alien_spawn= pygame.time.get_ticks()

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
        if not self.is_active() or self.is_defeated():
            return
        if self._check_spawn_timer():
            for i in range(self.boss.enemies_per_spawn):
                x = random.randint(self.boss.rect.centerx - 200, self.boss.rect.centerx + 200)
                y = random.randint(self.boss.rect.centery - 200, self.boss.rect.centery + 200)
                self.game.alien_manager.create_alien(x, y)


    def _check_spawn_timer(self):
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_alien_spawn >= self.boss.spawn_interval:
            self.last_alien_spawn = current_time
            return True
        else:
            return False


    def update(self):
        if self.boss is not None:
            self.boss.update()
            self.spawn_reinforcements()

    def draw(self):
        if self.boss is not None:
            self.screen.blit(self.boss.image, self.boss.rect)

    def reset(self):
        self.boss = None

    def is_defeated(self):
        return self.boss is not None and self.boss.is_dead()

    def is_active(self):
        return self.boss is not None