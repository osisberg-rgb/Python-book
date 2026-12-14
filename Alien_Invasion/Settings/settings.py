from screen_settings import Screen_Settings
from bullet_settings import Bullet_Settings
from ship_settings import Ship_Settings
from alien_settings import Alien_Settings
from scale_settings import Scale_Settings
from power_up_settings import Power_Up_Settings

class Settings:

    def __init__(self):
        self.screen_settings = Screen_Settings()
        self.bullet_settings = Bullet_Settings()
        self.ship_settings = Ship_Settings()
        self.alien_settings = Alien_Settings()
        self.scale_settings = Scale_Settings()
        self.power_up_settings = Power_Up_Settings()


        self.initialize_dynamic_settings()


    def initialize_dynamic_settings(self):
        #Alien settings
        self.alien_settings.alien_speed
        self.alien_settings.fleet_drop_speed
        self.alien_settings.alien_points

        #Ship settings
        self.ship_settings.ship_speed

        #bullet settings
        self.bullet_settings.bullet_speed


    def increase_speed(self):
        self.speedup_scale = self.scale_settings.speedup_scale
        self.score_scale = self.scale_settings.score_scale

        #Bullet
        self.bullet_settings.bullet_speed *= self.speedup_scale

        #Ship
        self.ship_settings.ship_speed *= self.speedup_scale

        #Alien 
        self.alien_settings.alien_speed *= self.speedup_scale
        self.alien_settings.alien_points = int(self.alien_settings.alien_points * self.score_scale)
