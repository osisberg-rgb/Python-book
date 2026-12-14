from pathlib import Path
import json

class GameStats:

    def __init__(self, ai_game):
        self.ship_settings = ai_game.settings.ship_settings
        self.reset_stats()
        self.score = 0 
        path = Path('high_score.json')
        if path.exists():
            content = path.read_text()
            self.high_score = json.loads(content)
        else:
            self.high_score = 0

    def reset_stats(self):
        self.ship_left = self.ship_settings.ship_limit



