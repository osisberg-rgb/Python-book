import pygame
import random
from PowerUps.speedBoost import SpeedBoost
from PowerUps.extraHeart import ExtraHeart
from PowerUps.extraBullet import ExtraBullet

class PowerUpManager():

    def __init__(self, ai_game):
        self.game = ai_game
        self.ship = self.game.ship
        self.screen = ai_game.screen
        self.screen_settings = ai_game.settings.screen_settings
        self.power_ups = pygame.sprite.Group()
        self.power_up_types = [SpeedBoost, SpeedBoost, ExtraHeart, ExtraBullet, ExtraBullet]
        self.active_power_ups = {}
        self.ship_left = ai_game.settings.ship_settings


    def update(self):
        self.power_ups.update()
        self._check_collisions()
        self._update_active()
        self._remove_off_screen()

    def draw(self):
        self.power_ups.draw(self.screen)

    def _remove_off_screen(self):
        for power_up in self.power_ups:
            if power_up.rect.top >= self.screen_settings.screen_height:
                self.power_ups.remove(power_up)


    def spawn(self, collisions):
        for aliens in collisions.values():
            for alien in aliens:
                num = random.randint(1, 6)
                if num == 1:
                    new_power_up = random.choice(self.power_up_types)(self.game)

                    new_power_up.rect.center = alien.rect.center

                    new_power_up.x = float(new_power_up.rect.x)
                    new_power_up.y = float(new_power_up.rect.y)

                    self.power_ups.add(new_power_up)
                else:
                    break

    def _check_collisions(self):
        collisions = pygame.sprite.spritecollide(
            self.ship, self.power_ups, True
        )

        for collision in collisions:
            power_up_type = type(collision)
            self.game.sound_manager.play("power_up")
            if collision.duration == 0:
                collision.activate()
                print(self.ship_left.ship_limit)
                continue

            if power_up_type in self.active_power_ups:
                self.active_power_ups[power_up_type].start_timer()
            else:
                collision.activate()
                collision.start_timer()
                self.active_power_ups[power_up_type] = collision

    def _update_active(self):   
        for power_up_type, power_up in list(self.active_power_ups.items()):
            if power_up.is_expired():
                power_up.deactivate()
                self.active_power_ups.pop(power_up_type)

    def reset(self):
        self.power_ups.empty()
        for power_up in list(self.active_power_ups.values()):
            power_up.deactivate()
        self.active_power_ups.clear()