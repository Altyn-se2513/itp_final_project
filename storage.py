import json
import os
from player import Player

class Storage:
    def __init__(self, path: str):
        self.path = path
        self.players = self.load()

    def load(self):
        if not os.path.exists(self.path):
            return {}
        
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        return {int(k): v for k, v in data.items()}

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.players, f, ensure_ascii=False, indent=2)

    def get_player(self, user_id: int) -> Player:
        if user_id not in self.players:
            self.players[user_id] = {"score": 0}
        
        p = Player(user_id)
        p.score = self.players[user_id]["score"]
        return p
    def update_player(self, player: Player):
        self.players[player.user_id] = {"score": player.score}
        self.save()