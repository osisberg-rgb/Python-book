import pygame
import sys


class CheckEvent:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.ship = ai_game.ship
        


    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()


            self.key_movement(event)
            

    def key_movement(self, event):
        #Pressing keys down
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_q:
                sys.exit()

            if event.key == pygame.K_RIGHT:
                self.ship.movement_right = True

            if event.key == pygame.K_LEFT:
                self.ship.movement_left = True


            if event.key == pygame.K_SPACE:
                self.ai_game.sound_manager.play("shoot")
                self.ai_game.bullet_manager.fireBullet()



        #Relizing the keys
        elif event.type == pygame.KEYUP:

            #Right arrow
            if event.key == pygame.K_RIGHT:
                    self.ship.movement_right = False

            #Left arrow
            if event.key == pygame.K_LEFT:
                self.ship.movement_left = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            self._check_play_button(mouse_pos)


    def _check_play_button(self, mouse_pos):
        button_clicked = self.ai_game.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.ai_game.game_active:
            self.ai_game.power_up_manager.reset()
            self.ai_game.settings.initialize_dynamic_settings()
            self.ai_game.game_active = True
            self.ai_game.stats.reset_stats()
            self.ai_game.sb.prep_score()
            self.ai_game.sound_manager.start_music()
            self.ai_game.boss_manager.reset()
            #getting rid of any alien before restart
            self.ai_game.bullet_manager.reset()
            self.ai_game.alien_manager.reset()

            #making the new fleet
            self.ai_game.fleet_manager.create_fleet()
            self.ship.center_ship()

            #hiding
            pygame.mouse.set_visible(False)

