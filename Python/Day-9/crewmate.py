from player import Player


class Crewmate(Player):
    """Crewmate player with tasks"""

    def __init__(self, name: str, color: str):
        super().__init__(name, color)
        self.tasks = []

    def role(self) -> str:
        return "Crewmate"

    def assign_tasks(self, tasks: list):
        self.tasks = tasks

    def do_task(self, task: str):
        if task in self.tasks:
            print(f"{self.name} completed task: {task}")
            self.tasks.remove(task)
        else:
            print(f"{self.name} has no such task {task}")
