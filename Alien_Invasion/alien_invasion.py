import pygame
from Settings.settings import Settings
from game_stats import GameStats
from Entities.Ship.ship import Ship
from check_event import CheckEvent
from UI.button import Button
from UI.scoreboard import Scoreboard
from PowerUps.powerUpManager import PowerUpManager
from Entities.Alien.alien_manager import Alien_Manager
from Entities.Alien.Normal_Alien.fleet_manager import Fleet_Manager
from UI.lives import Lives
from UI.boss_health_bar import Boss_Health_bar
from Settings.background import BackGround
from Entities.Bullet.bullet_manager import Bullet_Manager
from Entities.Ship.ship_manager import Ship_Manager
from Entities.Alien.Bosses.boss_manager import Boss_Manager
from UI.ui_manager import UI_Manager
from Audio.sound_manager import Sound_Manager
from Levels.level_manager import Level_manager

class AlienInvasion: 
    """Overall class to manage game assets and behavior"""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()

        self.settings = Settings()

        self.screen_settings = self.settings.screen_settings
        self.alien_settings = self.settings.alien_settings
        self.bullet_settings = self.settings.bullet_settings

        self.stats = GameStats(self)

        self.screen = pygame.display.set_mode(
            (
                self.screen_settings.screen_width,
                self.screen_settings.screen_height
            ),
            pygame.FULLSCREEN
        )
        self.sb = Scoreboard(self)
        self.game_active = False
        self.ship = Ship(self)
        self.background = BackGround(self)

        self.bullets = pygame.sprite.Group()
        self.check_events = CheckEvent(self)

        pygame.display.set_caption("Alien invasion")

        self.play_button = Button(self, "Play")
        self.lives_shown = Lives(self)

        self.power_up_manager = PowerUpManager(self)
        self.alien_manager = Alien_Manager(self)
        self.fleet_manager = Fleet_Manager(self)
        self.boss_manager = Boss_Manager(self)
        self.bullet_manager = Bullet_Manager(self)
        self.ship_manager = Ship_Manager(self)
        self.boss_health_bar = Boss_Health_bar(self)
        self.ui_manager = UI_Manager(self)
        self.sound_manager = Sound_Manager(self)
        self.level_manager = Level_manager(self)

        

        self.fleet_manager.create_fleet()


    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self.check_events._check_events()
            if self.game_active:
                self.background.update()
                self.power_up_manager.update()
                self.boss_manager.update()
                self.ship_manager.update()
                self.alien_manager.update()
                self.bullet_manager.update()
                self.level_manager.update()
            self._update_screen()
            self.clock.tick(60)
    


    def _update_screen(self):

        #BackGround color
        self.background.draw()
        self.ship_manager.draw()
        self.alien_manager.draw() 
        self.power_up_manager.draw()
        self.bullet_manager.draw()
        self.boss_manager.draw()
        self.ui_manager.draw()
        #Make the most recently drawn screen visible
        pygame.display.flip()



if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()