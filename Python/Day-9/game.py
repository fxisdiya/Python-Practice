from player import Player


class Game:
    """Among Us Game Management"""

    def __init__(self):
        self.players = []
        self.tasks = ["Fix Wiring", 
                      "Swipe Card", 
                      "Upload Data", 
                      "Clean O2 Filter"]

    def add_player(self, player: Player):
        self.players.append(player)

    def start(self):
        print("Game Started with players:")
        for p in self.players:
            print(f" - {p.name} ({p.color}) as {p.role()}")

    def call_meeting(self, caller: Player):
        print(f" {caller.name} called an emergency meeting!")
        alive_players = [p for p in self.players if p.is_alive]
        print("Alive players:", [p.name for p in alive_players])
