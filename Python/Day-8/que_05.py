# Design classes, their objects and methods for the game Among Us.


class Player:
    def __init__(self, name, role, alive):
        self.name = name
        self.role = role
        self.alive = alive
    

class Task:
    def __init__(self, name, description, players, completed):
        self.players = players
        self.name = name
        self.description = description
        self.completed = completed


class Meeting:
    def __init__(self, name, description, players, votes):
        self.players = players
        self.name = name
        self.description = description
        self.votes = votes


class Game:
    def __init__(self, players, task, meeting):
        self.players = players
        self.task = task
        self.meeting = meeting
