
class BackGround():

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.image = ai_game.screen_settings.bg_image
        self.height = self.image.get_height()

        self.y = 0
        self.speed = 2

    def update(self):
        self.y += self.speed

        if self.y >= self.height:
            self.y = 0

    def draw(self):
        self.screen.blit(self.image, (0, self.y))
        self.screen.blit(self.image, (0, self.y - self.height))