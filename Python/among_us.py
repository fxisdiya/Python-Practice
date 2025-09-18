import random


class Player:
    def __init__(self, name, color, role="Crewmate"):
        self.name = name
        self.color = color
        self.role = role
        self.alive = True
        self.tasks = []

    def __str__(self):
        status = "Alive" if self.alive else "Dead"
        return f"{self.name} ({self.color}) - {self.role} [{status}]"

    def assign_tasks(self, available_tasks, num=2):
        """Assign random tasks if crewmate"""
        if self.role == "Crewmate":
            self.tasks = random.sample(available_tasks, num)

    def do_task(self):
        if self.role == "Crewmate" and self.alive and self.tasks:
            task = self.tasks.pop(0)
            print(f"{self.name} completed task: {task}")
        elif not self.tasks:
            print(f"{self.name} has no tasks left.")


class Game:
    def __init__(self):
        self.players = []
        self.impostor = None
        self.available_tasks = ["Fix Wires", "Swipe Card", "Clean O2", "Upload Data", "Align Engine"]

    def add_player(self, player):
        self.players.append(player)

    def assign_roles(self):
        impostor = random.choice(self.players)
        impostor.role = "Impostor"
        self.impostor = impostor
        for p in self.players:
            p.assign_tasks(self.available_tasks)

    def alive_players(self):
        return [p for p in self.players if p.alive]

    def start(self):
        print("\nGame Started with players:")
        for p in self.players:
            print(f" - {p.name} ({p.color}) as {p.role}")
        print(f"\nImpostor is secretly: {self.impostor.name}\n")

    def kill(self, impostor, victim_name):
        victim = next((p for p in self.alive_players() if p.name.lower() == victim_name.lower()), None)
        if not victim:
            print("No such alive player!")
            return
        if victim == impostor:
            print("Impostor cannot kill themselves!")
            return
        victim.alive = False
        print(f"{impostor.name} killed {victim.name}!")
        self.check_winner()

    def meeting(self):
        print("\nMeeting Called! Time to vote:")
        alive = self.alive_players()
        votes = {}
        for voter in alive:
            vote = random.choice([p for p in alive if p != voter])
            print(f"{voter.name} voted for {vote.name}")
            votes[vote] = votes.get(vote, 0) + 1
        # eject player with max votes
        ejected = max(votes, key=votes.get)
        ejected.alive = False
        print(f"\n{ejected.name} was ejected!")
        self.check_winner()

    def check_winner(self):
        alive = self.alive_players()
        impostors = [p for p in alive if p.role == "Impostor"]
        crewmates = [p for p in alive if p.role == "Crewmate"]

        # check if all tasks are done
        all_tasks_done = all(len(p.tasks) == 0 for p in self.players if p.role == "Crewmate")

        if not impostors:
            print("\n✅ Crewmates Win! Impostor was ejected.")
            exit()
        elif all_tasks_done:
            print("\n✅ Crewmates Win! All tasks completed.")
            exit()
        elif len(impostors) >= len(crewmates):
            print("\n❌ Impostor Wins! Crewmates are outnumbered.")
            exit()

    def show_tasks(self):
        for p in self.players:
            if p.role == "Crewmate" and p.alive:
                print(f"{p.name}'s tasks left: {p.tasks}")


if __name__ == "__main__":
    game = Game()

    n = int(input("Enter number of players: "))
    for i in range(n):
        name = input(f"Enter name for player {i+1}: ")
        color = input(f"Enter color for {name}: ")
        game.add_player(Player(name, color))

    game.assign_roles()
    game.start()

    while True:
        print("\nAlive Players:", [p.name for p in game.alive_players()])
        action = input("Choose action (task/kill/meeting/tasks/exit): ").lower().strip()

        if action == "task":
            name = input("Who is doing a task? ")
            player = next((p for p in game.players if p.name.lower() == name.lower()), None)
            if player:
                player.do_task()
                game.check_winner()
            else:
                print("Player not found.")

        elif action == "kill":
            if game.impostor.alive:
                victim_name = input("Enter name of victim: ")
                game.kill(game.impostor, victim_name)
            else:
                print("Impostor is already dead!")

        elif action == "meeting":
            game.meeting()

        elif action == "tasks":
            game.show_tasks()

        elif action == "exit":
            break

        else:
            print("Invalid action!")
