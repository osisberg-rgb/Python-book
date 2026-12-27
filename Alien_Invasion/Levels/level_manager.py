
class Level_manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.stats = ai_game.stats
        self.settings = ai_game.settings
        self.fleet_manager = ai_game.fleet_manager
        self.alien_manager = ai_game.alien_manager
        self.boss_manager = ai_game.boss_manager
        self.bullet_manager = ai_game.bullet_manager
        self.sb = ai_game.sb

        self.boss_levels = [5, 10, 15]


    def start_level(self):
        if self.is_boss_level():
            self.boss_manager.spawn_boss(self.stats.level)
        else:
            self.fleet_manager.create_fleet()

    def next_level(self):
        self.reset()
        self.settings.increase_speed()
        self.stats.increase_level()
        self.sb.prep_level()
        self.start_level()


    def is_boss_level(self):
        return self.stats.level in self.boss_levels

    def is_level_completed(self):
        if self.is_boss_level():
            return self.boss_manager.is_defeated()
        else:
            return self.alien_manager.is_empty()
        
    def update(self):
        if self.game.game_active and self.is_level_completed():
            self.next_level()

    def reset(self):
        self.alien_manager.reset()
        self.bullet_manager.reset()
        self.boss_manager.reset()