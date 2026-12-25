import sys
import pygame
from time import sleep
from Settings.settings import Settings
from game_stats import GameStats
from ship import Ship
from check_event import CheckEvent
from Bullet.bullet import Bullet
from Alien.alien import Alien
from button import Button
from scoreboard import Scoreboard
from PowerUps.powerUpManager import PowerUpManager
from Alien.alien_manager import Alien_Manager
from Alien.fleet_manager import Fleet_Manager
from lives import Lives
from Settings.background import BackGround
from Bullet.bullet_manager import Bullet_Manager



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

        self.screen = pygame.display.set_mode((self.screen_settings.screen_width, self.screen_settings.screen_height))
        self.sb = Scoreboard(self)
        self.game_active = False
        self.ship = Ship(self)
        self.background = BackGround(self)

        self.bullets = pygame.sprite.Group()

        self.power_up_manager = PowerUpManager(self)
        self.alien_manager = Alien_Manager(self)
        self.fleet_manager = Fleet_Manager(self)
        self.bullet_manager = Bullet_Manager(self)

        self.fleet_manager.create_fleet()
        self.check_events = CheckEvent(self)

        pygame.display.set_caption("Alien invasion")

        self.play_button = Button(self, "Play")
        self.lives_shown = Lives(self)


    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self.check_events._check_events()
            if self.game_active:
                self.background.update()
                self.power_up_manager.update()
                self.ship.update()
                self.alien_manager.update()
                self.bullet_manager.update()
            self._update_screen()
            self.clock.tick(60)



    def _update_screen(self):

        #BackGround color
        self.screen.blit(self.screen_settings.bg_image, (0, 0))
        self.background.draw()
        self.ship.blitme()
        self.alien_manager.draw() 
        self.power_up_manager.draw()

        self.sb.show_score()
        self.sb.show_level()
        self.lives_shown.draw()
        if not self.game_active:
            self.play_button.draw_button()

        self.bullet_manager.draw()
        #Make the most recently drawn screen visible
        pygame.display.flip()



    def _ship_hit(self):

        if self.stats.ship_left >= 1:
            self.stats.ship_left -= 1
            self.bullet_manager.reset()
            self.power_up_manager.reset()
            self.alien_manager.reset()
            self.fleet_manager.create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else: 
            self.game_active = False
            pygame.mouse.set_visible(True)


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()