from abc import ABC, abstractmethod


class Player(ABC):
    """Base Player class for Among Us"""

    def __init__(self, name: str, color: str):
        self.name = name
        self.color = color
        self.is_alive = True

    @abstractmethod
    def role(self) -> str:
        """Return player role"""
        pass

    def report_body(self):
        if self.is_alive:
            print(f"{self.name} ({self.color}) has reported a dead body!")

    def vote(self, player_name: str):
        if self.is_alive:
            print(f"{self.name} voted to eject {player_name}")
