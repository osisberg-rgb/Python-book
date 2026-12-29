import pygame

class Boss_Health_bar():

    def __init__(self, ai_game):
        self.game = ai_game
        self.screen = ai_game.screen
        self.boss_manager = ai_game.boss_manager

        self.width = 200
        self.height = 12
        self.background_color = (60, 60, 60)

    def draw(self):
        if not self.boss_manager.is_active():
            return
        
        percentage = self.boss_manager.boss.get_health_percentage()
        health_width = max(0, self.width * (percentage / 100))

        x = self.boss_manager.boss.rect.centerx - self.width // 2
        y = self.boss_manager.boss.rect.top - self.height - 10

        match percentage:
            case p if p > 80:
                self.health_color = (30, 210, 0)
            case p if p > 60:
                self.health_color = (119, 210, 0)
            case p if p > 40: 
                self.health_color = (197, 210, 0)
            case p if p > 20:
                self.health_color = (210, 134, 0)
            case _:
                self.health_color = (210, 21, 0)

        background_rect = pygame.Rect(x, y, self.width, self.height)

        health_rect = pygame.Rect(x, y, int(health_width), self.height)

        pygame.draw.rect(self.screen, self.background_color, background_rect)
        pygame.draw.rect(self.screen, self.health_color, health_rect)