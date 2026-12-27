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
        self.boss_manager = ai_game.boss_manager


        self.last_alien_shot = pygame.time.get_ticks()
        self.alien_fire_interval = 3000

    def update(self):
        self.bullets.update()
        self.alien_bullets.update()
        self._check_alien_shooting()
        self.bullet_alien_collision()
        self.alien_bullet_collision()
        self.bullet_boss_collision()
        self._remove_off_screen()



    def bullet_alien_collision(self):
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



    def bullet_boss_collision(self):
        if not self.boss_manager.is_active():
            return

        boss = self.boss_manager.boss

        if boss.is_dead():
            return

        collisions = pygame.sprite.spritecollide(
            boss, self.bullets, True
        )

        for bullet in collisions:
            boss.take_damage()

            if boss.is_dead():
                self.stats.score += boss.points
                self.game.sound_manager.play("alien_hit_sound")
                self.sb.prep_score()
                self.sb.check_high_score()
                break

    def alien_bullet_collision(self):
        collisions = pygame.sprite.spritecollide(
            self.game.ship, self.alien_bullets, True
        )

        if collisions:
            self.game.ship_manager.ship_hit()




    def draw(self):
        for bullet in self.bullets.sprites():
            bullet.blitme()
        for bullet in self.alien_bullets.sprites():
            bullet.blitme()

    def fireBullet(self):
        if len(self.bullets) + self.bullet_settings.bullets_per_shot <= self.bullet_settings.bullets_allowed:
            for i in range(self.bullet_settings.bullets_per_shot):
                new_bullet = Player_Bullet(self.game)
                offset = (i - (self.bullet_settings.bullets_per_shot - 1) / 2) * 20
                new_bullet.rect.x += int(offset)
                self.bullets.add(new_bullet)


    def fire_alien_bullet(self, alien):
        new_bullet = Alien_Bullet(self.game, alien)
        self.alien_bullets.add(new_bullet)

    def _check_alien_shooting(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_alien_shot >= self.alien_fire_interval:
            if self.alien_manager.aliens:
                alien = random.choice(self.alien_manager.aliens.sprites())
                self.fire_alien_bullet(alien)
                self.last_alien_shot = current_time


    def _remove_off_screen(self):
        for bullet in self.bullets.sprites():
            if bullet.is_off_screen():
                self.bullets.remove(bullet)

        for bullet in self.alien_bullets.sprites():
            if bullet.is_off_screen():
                self.alien_bullets.remove(bullet)

    def reset(self):
        self.bullets.empty()
        self.alien_bullets.empty()