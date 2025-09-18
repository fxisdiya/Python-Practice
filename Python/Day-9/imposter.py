from player import Player


class Impostor(Player):
    """Impostor player with sabotage and kill abilities"""

    def __init__(self, name: str, color: str):
        super().__init__(name, color)

    def role(self) -> str:
        return "Impostor"

    def kill(self, player: Player):
        if self.is_alive and player.is_alive:
            player.is_alive = False
            print(f"{self.name} killed {player.name}!")

    def sabotage(self, system: str):
        if self.is_alive:
            print(f"{self.name} sabotaged the {system} system!")
