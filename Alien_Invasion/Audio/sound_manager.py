import pygame

class Sound_Manager():

    def __init__(self, ai_game):
        pygame.mixer.init()
        pygame.mixer.music.load("Audio/sounds/gameplay.ogg")

        self.volume = 0.3
        pygame.mixer.music.set_volume(self.volume)

        #sound effects
        self.effects_volume = 0.3
        self.sounds = {
            "shoot": pygame.mixer.Sound("Audio/sounds/shoot.wav"),
            "explosion": pygame.mixer.Sound("Audio/sounds/explosion.wav"),
            "power_up": pygame.mixer.Sound("Audio/sounds/power_up.wav"),
            "level_up_sound": pygame.mixer.Sound("Audio/sounds/level_up.wav"),
            "alien_hit_sound": pygame.mixer.Sound("Audio/sounds/alien_hit.wav")
        }

    def start_music(self):
        pygame.mixer.music.play(-1)

    def stop_music(self):
        pygame.mixer.music.stop()

    def play(self, name):
        for sound in self.sounds.values():
            sound.set_volume(self.effects_volume)
        if name in self.sounds:
            self.sounds[name].play()