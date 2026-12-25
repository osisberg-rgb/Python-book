from Entities.Alien.alien import Alien


class Basic_alien(Alien):


    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            1,
            "Entities/Alien/Alien_images/Yellow_Ship/shipYellow.bmp",
            20
        )
