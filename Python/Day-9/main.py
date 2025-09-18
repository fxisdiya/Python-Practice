# from crewmate import Crewmate
# from imposter import Impostor
# from game import Game

# if __name__ == "__main__":
#     game = Game()

#     num_players = int(input("Enter number of players: "))

#     for i in range(num_players):
#         name = input(f"Enter name for player {i+1}: ")
#         color = input(f"Enter color for {name}: ")
#         role = input(f"Is {name} an Impostor or Crewmate? ").strip().lower()
#         if role in ["impostor", "imposter"]:   # accept both spellings
#             player = Impostor(name, color)
#         elif role in ["crewmate", "crew"]:
#             player = Crewmate(name, color)
#         else:
#             print("Invalid role! Defaulting to Crewmate.")
#             player = Crewmate(name, color)

#         game.add_player(player)

#     # Assign tasks only to Crewmates
#     for player in game.players:
#         if isinstance(player, Crewmate):
#             player.assign_tasks(["Fix Wiring", "Swipe Card", "Upload Data", "Clean O2 Filter"])

#     # Start game
#     game.start()

#     # --- Simple Game Loop ---
#     while True:
#         # Check win conditions
#         alive_crewmates = [p for p in game.players if isinstance(p, Crewmate) and p.is_alive]
#         alive_impostors = [p for p in game.players if isinstance(p, Impostor) and p.is_alive]

#         # Crewmates win
#         if all(len(p.tasks) == 0 for p in alive_crewmates):
#             print("🎉 All tasks completed! Crewmates win!")
#             break

#         # Impostors win
#         if len(alive_impostors) >= len(alive_crewmates):
#             print("😈 Impostors win! Crewmates are outnumbered.")
#             break

#         # Show alive players
#         print("\nAlive Players:", [p.name for p in game.players if p.is_alive])
#         action = input("Choose action (task/kill/report/meeting/exit): ").strip().lower()

#         if action == "task":
#             # Crewmate does task
#             name = input("Who is doing the task? ")
#             player = next((p for p in alive_crewmates if p.name == name), None)
#             if player:
#                 print(f"Available tasks: {player.tasks}")
#                 task_choice = input("Enter task name: ")
#                 player.do_task(task_choice)
#             else:
#                 print("Invalid or dead player.")

#         elif action == "kill":
#             # Impostor kills
#             killer_name = input("Who is the impostor? ")
#             killer = next((p for p in alive_impostors if p.name == killer_name), None)
#             if killer:
#                 target_name = input("Who should be killed? ")
#                 target = next((p for p in game.players if p.name == target_name and p.is_alive), None)
#                 if target:
#                     killer.kill(target)
#                 else:
#                     print("Invalid or already dead target.")
#             else:
#                 print("Invalid impostor.")

#         elif action == "report":
#             reporter_name = input("Who is reporting? ")
#             reporter = next((p for p in game.players if p.name == reporter_name and p.is_alive), None)
#             if reporter:
#                 reporter.report_body()
#                 game.call_meeting(reporter)

#                 # Voting
#                 votes = {}
#                 for voter in [p for p in game.players if p.is_alive]:
#                     choice = input(f"{voter.name}, vote someone to eject (or skip): ")
#                     if choice != "skip":
#                         votes[choice] = votes.get(choice, 0) + 1

#                 if votes:
#                     ejected = max(votes, key=votes.get)
#                     target = next((p for p in game.players if p.name == ejected and p.is_alive), None)
#                     if target:
#                         target.is_alive = False
#                         print(f"🚀 {target.name} was ejected!")
#             else:
#                 print("Invalid reporter.")

#         elif action == "meeting":
#             caller_name = input("Who is calling the meeting? ")
#             caller = next((p for p in game.players if p.name == caller_name and p.is_alive), None)
#             if caller:
#                 game.call_meeting(caller)
#             else:
#                 print("Invalid caller.")

#         elif action == "exit":
#             print("Game ended manually.")
#             break

#         else:
#             print("Invalid action.")

from crewmate import Crewmate
from imposter import Impostor
from game import Game
import random

if __name__ == "__main__":
    game = Game()

    num_players = int(input("Enter number of players: "))
    num_impostors = max(1, num_players // 4)
    impostor_indices = random.sample(range(num_players), num_impostors)

    for i in range(num_players):
        name = input(f"Enter name for player {i+1}: ")
        color = input(f"Enter color for {name}: ")
        if i in impostor_indices:
            player = Impostor(name, color)
        else:
            player = Crewmate(name, color)
        game.add_player(player)

    for player in game.players:
        if isinstance(player, Crewmate):
            player.assign_tasks(random.sample(game.tasks, 2))

    game.start()

    while True:
        # Win conditions
        alive_crewmates = [p for p in game.players if isinstance(p, Crewmate) and p.is_alive]
        alive_impostors = [p for p in game.players if isinstance(p, Impostor) and p.is_alive]

        if not alive_impostors:
            print("🎉 Crewmates win! All impostors eliminated.")
            break
        if not alive_crewmates:
            print("😈 Impostors win! No crewmates left.")
            break
        if alive_crewmates and all(len(p.tasks) == 0 for p in alive_crewmates):
            print("🎉 Crewmates win! All tasks completed.")
            break

        print("\nAlive Players:", [p.name for p in game.players if p.is_alive])
        action = input("Choose action (task/kill/report/meeting/exit): ").strip().lower()

        # handle actions (task, kill, report...) same as your code but with role checks
