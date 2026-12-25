import pygame
import random
from Entities.Bullet.player_bullet import Player_Bullet
from Entities.Bullet.alien_bullet import Alien_Bullet

class Bullet_Manager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.bullet_settings = ai_game.settings.bullet_settings
        self.bullets = ai_game.bullets
        self.alien_bullets = pygame.sprite.Group()
        self.alien_manager = ai_game.alien_manager
        self.sb = ai_game.sb
        self.power_up_manager = ai_game.power_up_manager
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        self.fleet_manager = ai_game.fleet_manager

    def update(self):
        self.bullets.update()

        collisions = pygame.sprite.groupcollide(
            self.bullets, self.alien_manager.aliens, True, False
        )

        destroyed_aliens = {}

        for bullet, aliens in collisions.items():
            for alien in aliens:
                if alien.is_dead():
                    continue

                alien.take_damage()

                if alien.is_dead():
                    alien.kill()
                    self.stats.score += alien.points

                    destroyed_aliens.setdefault(bullet, []).append(alien)

        if destroyed_aliens:
            self.game.sound_manager.play("alien_hit_sound")
            self.sb.prep_score()
            self.sb.check_high_score()
            self.power_up_manager.spawn(destroyed_aliens)

        if not self.alien_manager.aliens:
            self.settings.increase_speed()
            self.stats.increase_level()
            self.sb.prep_level()
            self.bullets.empty()
            self.fleet_manager.create_fleet()

        self._remove_off_screen()

    def draw(self):
        for bullet in self.bullets.sprites():
            bullet.blitme()

    def fireBullet(self):
        if len(self.bullets) + self.bullet_settings.bullets_per_shot <= self.bullet_settings.bullets_allowed:
            for i in range(self.bullet_settings.bullets_per_shot):
                new_bullet = Player_Bullet(self.game)
                offset = (i - (self.bullet_settings.bullets_per_shot - 1) / 2) * 20
                new_bullet.rect.x += int(offset)
                self.bullets.add(new_bullet)


    def fire_alien_bullet(self, alien):
        pygame.time.get_ticks()
        random.choice(self.alien_manager.aliens.sprites())
        new_bullet = Alien_Bullet(self.game, alien)
        self.alien_bullets.add(new_bullet)


    def _remove_off_screen(self):
        for bullet in self.bullets.sprites():
            if bullet.is_off_screen():
                self.bullets.remove(bullet)

    def reset(self):
        self.bullets.empty()