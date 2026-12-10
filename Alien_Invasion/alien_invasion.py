import sys

import pygame
from time import sleep
from settings import Settings
from game_stats import GameStats
from ship import Ship
from check_event import CheckEvent
from bullet import Bullet
from alien import Alien
from button import Button
from scoreboard import Scoreboard
from Alien_Invasion.PowerUps.speedBoost import SpeedBoost



class AlienInvasion: 
    """Overall class to manage game assets and behavior"""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()

        self.settings = Settings()
        self.stats = GameStats(self)


        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.sb = Scoreboard(self)
        self.game_active = False
        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()

        self.aliens = pygame.sprite.Group()

        self.powerUps = pygame.sprite.Group()

        self._create_fleet()

        self.check_events = CheckEvent(self)

        pygame.display.set_caption("Alien invasion")

        self.play_button = Button(self, "Play")


    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self.check_events._check_events()
            if self.game_active:
                self.ship.update()
                self._update_alien()
                self._update_bullet()
                self.powerUpCollision()
            self._update_screen()
            self.clock.tick(60)



    def _update_screen(self):
        #BackGround color
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        self.aliens.draw(self.screen) 
        self.powerUps.draw(self.screen)

        self.sb.show_score()

        if not self.game_active:
            self.play_button.draw_button()

        for bullet in self.bullets.sprites():
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
            else:
                bullet.blitme()

        #Make the most recently drawn screen visible
        pygame.display.flip()


    def _update_alien(self):
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()


        self._check_alien_bottom()


    def _update_bullet(self):
        self.bullets.update()
        self.powerUps.update()

        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if collisions:
            self.stats.score += self.settings.alien_points
            self.sb.prep_score()
            self.sb.check_high_score()

            self.newpowerUp(collisions)


        if not self.aliens:
            self.settings.increase_speed()
            self.bullets.empty()
            self.settings.alien_speed += 0.5
            self._create_fleet()


    def fireBullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _create_alien(self, x_postion, y_position):
        new_alien = Alien(self)
        new_alien.x = x_postion
        new_alien.rect.x = x_postion
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)


    def _create_fleet(self):

        alien = Alien(self)
        alien_witdth, alien_height = alien.rect.size



        current_x, current_y = alien_witdth, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_witdth):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_witdth

            current_x = alien_witdth
            current_y += 2 * alien_height


    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1


    def _check_alien_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break


    def _ship_hit(self):

        if self.stats.ship_left >= 0:
            self.stats.ship_left -= 1
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else: 
            self.game_active = False
            pygame.mouse.set_visible(True)


    def newpowerUp(self, collisions):
        for aliens in collisions.values():
            for alien in aliens:
                new_power_up = SpeedBoost(self)
                new_power_up.rect.center = alien.rect.center

                new_power_up.x = float(new_power_up.rect.x)
                new_power_up.y = float(new_power_up.rect.y)

                self.powerUps.add(new_power_up)

    def powerUpCollision(self):
        collisions = pygame.sprite.spritecollide(
            self.ship, self.powerUps, True
        )

        for powerup in collisions:
            self.activate_speed_boost()
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()