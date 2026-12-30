import pygame
from Entities.Alien.alien import Alien

class Boss(Alien):

    def __init__(self, ai_game, health, images, points, bullets):
        super().__init__(ai_game, health, images[0], points)
        self.game = ai_game
        self.max_health = health
        self.health = health
        self.bullets = bullets

        self.images = []
        for image_path in images:
            image = pygame.image.load(image_path)
            image = pygame.transform.scale(image, (256, 256))
            self.images.append(image)

        self.image = self.images[0]
        self.rect = self.image.get_rect()

        self.point = points
        self.speed = 1

        self.rect.midtop = self.screen.get_rect().midtop
        self.rect.y += 80
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.direction = 1
        self.last_attack = pygame.time.get_ticks()
        self.attack_interval = 3000



    def update(self):
        if self.check_edges():
            self.direction *= -1
        self.x += self.speed * self.direction
        self.rect.x = self.x

        if not self.is_dead() and self._check_attack_timer():
            self.attack()


    def _check_attack_timer(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_attack >= self.attack_interval:
            self.last_attack = current_time
            return True

        return False
        

    def take_damage(self):
        self.health -= 3
        self.update_image()

    def get_health_percentage(self):
        return (self.health/self.max_health)*100

    def update_image(self):
        percentage = self.get_health_percentage()

        match percentage:
            case p if p > 80:
                self.image = self.images[0]
            case p if p > 60:
                self.image = self.images[1]
            case p if p > 40:
                self.image = self.images[2]
            case p if p > 20:
                self.image = self.images[3]
            case p if p > 0:
                self.image = self.images[4]


    def is_dead(self):
        if self.health <= 0:
            return True
        else:
            return False

    def attack(self):
        pass