# Design classes, their objects and methods for the game Among Us.
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Callable, Iterable, Set
from enum import Enum, auto
import time
import uuid
from collections import defaultdict, Counter


# ---------- utilities / infra ----------

class Role(Enum):
    CREWMATE = auto()
    IMPOSTOR = auto()
    GHOST = auto()


class GameState(Enum):
    LOBBY = auto()
    RUNNING = auto()
    MEETING = auto()
    ENDED = auto()


class SabotageType(Enum):
    NONE = auto()
    LIGHTS = auto()
    OXYGEN = auto()
    REACTOR = auto()
    COMMS = auto()


@dataclass
class Event:
    name: str
    payload: dict


class EventBus:
    """Minimal pub/sub to decouple engine from UI/logging."""
    def __init__(self):
        self._subs: Dict[str, List[Callable[[Event], None]]] = defaultdict(list)

    def subscribe(self, event_name: str, fn: Callable[[Event], None]) -> None:
        self._subs[event_name].append(fn)

    def emit(self, name: str, **payload) -> None:
        for fn in self._subs.get(name, []):
            fn(Event(name, payload))


# ---------- world model ----------

@dataclass
class Room:
    name: str
    neighbors: Set[str] = field(default_factory=set)
    has_button: bool = False
    vent_group: Optional[str] = None  # same id = connected vents

    def link(self, other: "Room") -> None:
        self.neighbors.add(other.name)
        other.neighbors.add(self.name)


@dataclass
class MapGraph:
    rooms: Dict[str, Room] = field(default_factory=dict)

    def add_room(self, room: Room) -> None:
        self.rooms[room.name] = room

    def connect(self, a: str, b: str) -> None:
        self.rooms[a].link(self.rooms[b])

    def vent_destinations(self, from_room: str) -> List[str]:
        r = self.rooms[from_room]
        if not r.vent_group:
            return []
        group = r.vent_group
        return [x.name for x in self.rooms.values()
                if x.vent_group == group and x.name != from_room]


@dataclass
class Task:
    id: str
    name: str
    room: str
    is_common: bool = False
    completed_by: Set[str] = field(default_factory=set)

    def complete_for(self, player_id: str) -> None:
        self.completed_by.add(player_id)


@dataclass
class Sabotage:
    type: SabotageType
    room_targets: List[str]
    started_at: float
    duration_s: float
    fixed: bool = False

    def expired(self) -> bool:
        return (time.time() - self.started_at) > self.duration_s

    def fix(self) -> None:
        self.fixed = True


# ---------- players ----------

@dataclass
class Vote:
    voter_id: str
    target_id: Optional[str]  # None == skip


class Player(ABC):
    def __init__(self, name: str, role: Role, start_room: str):
        self.id = str(uuid.uuid4())
        self.name = name
        self.role = role
        self.alive: bool = True
        self.room: str = start_room
        self._cooldowns: Dict[str, float] = {}

    def __repr__(self) -> str:
        return f"Player(name={self.name!r}, role={self.role.name}, alive={self.alive}, room={self.room})"

    def move_to(self, target_room: str, game: "GameEngine") -> bool:
        if game.state != GameState.RUNNING or not self.alive:
            return False
        if target_room in game.map.rooms[self.room].neighbors:
            self.room = target_room
            game.events.emit("move", player=self.name, to=self.room)
            return True
        return False

    def chat(self, message: str, game: "GameEngine") -> None:
        # In real game: proximity / alive restrictions etc.
        game.events.emit("chat", player=self.name, message=message)

    def report_body(self, game: "GameEngine") -> bool:
        if game.state != GameState.RUNNING or not self.alive:
            return False
        corpse = game.find_corpse_in_room(self.room)
        if corpse:
            game.start_meeting(reported_dead_id=corpse)
            game.events.emit("report", by=self.name, room=self.room)
            return True
        return False

    def call_meeting(self, game: "GameEngine") -> bool:
        if game.state != GameState.RUNNING or not self.alive:
            return False
        if game.map.rooms[self.room].has_button and game.can_press_button(self.id):
            game.start_meeting(reported_dead_id=None)
            game.register_button_press(self.id)
            game.events.emit("emergency_meeting", by=self.name)
            return True
        return False

    def vote(self, target_id: Optional[str], meeting: "Meeting") -> None:
        if self.alive and meeting.open:
            meeting.cast(Vote(self.id, target_id))

    def _on_cd(self, key: str, cd: float) -> bool:
        now = time.time()
        last = self._cooldowns.get(key, 0.0)
        if now - last >= cd:
            self._cooldowns[key] = now
            return False  # not on cooldown
        return True


class Crewmate(Player):
    def __init__(self, name: str, start_room: str, tasks: List[Task]):
        super().__init__(name, Role.CREWMATE, start_room)
        self.tasks: Dict[str, Task] = {t.id: t for t in tasks}

    def perform_task(self, task_id: str, game: "GameEngine") -> bool:
        if not self.alive or game.state != GameState.RUNNING:
            return False
        task = self.tasks.get(task_id)
        if not task or task.room != self.room:
            return False
        task.complete_for(self.id)
        game.on_task_completed(self.id, task)
        game.events.emit("task_done", player=self.name, task=task.name, room=self.room)
        return True

    def fix_sabotage(self, game: "GameEngine") -> bool:
        sab = game.sabotage
        if not sab or sab.fixed or not self.alive:
            return False
        if self.room in sab.room_targets:
            sab.fix()
            game.events.emit("sabotage_fixed", by=self.name, type=sab.type.name)
            return True
        return False


class Impostor(Player):
    def kill(self, target: Player, game: "GameEngine", cooldown: float = 25.0) -> bool:
        if self.role != Role.IMPOSTOR or not self.alive or game.state != GameState.RUNNING:
            return False
        if self.room != target.room or not target.alive:
            return False
        if self._on_cd("kill", cooldown):
            return False
        target.alive = False
        game.register_corpse(target.id, self.room)
        game.events.emit("kill", killer=self.name, victim=target.name, room=self.room)
        return True

    def sabotage(self, game: "GameEngine", s_type: SabotageType, targets: List[str], duration: float) -> bool:
        if self.role != Role.IMPOSTOR or not self.alive or game.state != GameState.RUNNING:
            return False
        if game.sabotage and not game.sabotage.fixed:
            return False  # one at a time
        game.sabotage = Sabotage(s_type, targets, time.time(), duration)
        game.events.emit("sabotage_started", by=self.name, type=s_type.name, targets=targets)
        return True

    def vent(self, destination: str, game: "GameEngine") -> bool:
        room = game.map.rooms[self.room]
        if not room.vent_group:
            return False
        if destination in game.map.vent_destinations(self.room):
            self.room = destination
            game.events.emit("vent", player=self.name, to=destination)
            return True
        return False


# ---------- meetings ----------

class Meeting:
    def __init__(self, players: Iterable[Player], reported_dead_id: Optional[str]):
        self.id = str(uuid.uuid4())
        self.open: bool = True
        self.votes: Dict[str, Vote] = {}
        self.reported_dead_id = reported_dead_id
        self.eligible: Set[str] = {p.id for p in players if p.alive}

    def cast(self, vote: Vote) -> None:
        if vote.voter_id in self.eligible and self.open:
            self.votes[vote.voter_id] = vote

    def close_and_resolve(self) -> Optional[str]:
        self.open = False
        tally = Counter(v.target_id for v in self.votes.values())
        # ignore None (skip) when finding max
        candidates = {k: v for k, v in tally.items() if k is not None}
        if not candidates:
            return None
        top = max(candidates.values())
        winners = [pid for pid, c in candidates.items() if c == top]
        return winners[0] if len(winners) == 1 else None  # tie -> no ejection


# ---------- engine ----------

class GameEngine:
    def __init__(self, game_map: MapGraph, events: Optional[EventBus] = None):
        self.map = game_map
        self.events = events or EventBus()
        self.players: Dict[str, Player] = {}
        self.state: GameState = GameState.LOBBY
        self.sabotage: Optional[Sabotage] = None
        self._corpses: Dict[str, str] = {}  # player_id -> room
        self._button_presses: Set[str] = set()
        self._task_total: int = 0
        self._task_done: int = 0
        self._current_meeting: Optional[Meeting] = None

    # ----- lobby / start -----

    def add_player(self, player: Player) -> None:
        assert self.state == GameState.LOBBY
        self.players[player.id] = player
        if isinstance(player, Crewmate):
            self._task_total += len(player.tasks)
        self.events.emit("join", player=player.name, role=player.role.name)

    def start(self) -> None:
        assert self.state == GameState.LOBBY
        self.state = GameState.RUNNING
        self.events.emit("start")

    # ----- runtime helpers -----

    def on_task_completed(self, pid: str, task: Task) -> None:
        self._task_done += 1
        self._check_win_conditions()

    def register_corpse(self, pid: str, room: str) -> None:
        self._corpses[pid] = room

    def find_corpse_in_room(self, room: str) -> Optional[str]:
        for pid, r in self._corpses.items():
            if r == room:
                return pid
        return None

    def can_press_button(self, pid: str) -> bool:
        return pid not in self._button_presses

    def register_button_press(self, pid: str) -> None:
        self._button_presses.add(pid)

    # ----- meeting flow -----

    def start_meeting(self, reported_dead_id: Optional[str]) -> None:
        if self.state != GameState.RUNNING:
            return
        self.state = GameState.MEETING
        self._current_meeting = Meeting(self.players.values(), reported_dead_id)
        self.events.emit("meeting_started", reported_dead=reported_dead_id)

    def submit_vote(self, voter_id: str, target_id: Optional[str]) -> None:
        if self.state == GameState.MEETING and self._current_meeting:
            self._current_meeting.cast(Vote(voter_id, target_id))

    def end_meeting(self) -> None:
        if self.state != GameState.MEETING or not self._current_meeting:
            return
        ejected_id = self._current_meeting.close_and_resolve()
        self.events.emit("meeting_ended", ejected=ejected_id)
        if ejected_id and ejected_id in self.players:
            p = self.players[ejected_id]
            p.alive = False
            p.role = Role.GHOST
            self._corpses.pop(ejected_id, None)
        self._current_meeting = None
        self.state = GameState.RUNNING
        self._check_win_conditions()

    # ----- tick / checks -----

    def tick(self) -> None:
        """Call periodically in a real game loop."""
        # sabotage expiry
        if self.sabotage and not self.sabotage.fixed and self.sabotage.expired():
            # reactor/oxygen failure -> impostors win
            self.events.emit("sabotage_failed", type=self.sabotage.type.name)
            self._end_game(impostors_win=True)
            return

    def _check_win_conditions(self) -> None:
        if self.state == GameState.ENDED:
            return
        alive = [p for p in self.players.values() if p.alive]
        crewmates = [p for p in alive if p.role == Role.CREWMATE]
        impostors = [p for p in alive if p.role == Role.IMPOSTOR]
        if not impostors:
            self._end_game(impostors_win=False)
            return
        if len(impostors) >= len(crewmates):
            self._end_game(impostors_win=True)
            return
        if self._task_total > 0 and self._task_done >= self._task_total:
            self._end_game(impostors_win=False)
            return

    def _end_game(self, impostors_win: bool) -> None:
        self.state = GameState.ENDED
        self.events.emit("ended", impostors_win=impostors_win)


# build a tiny map
m = MapGraph()
m.add_room(Room("Cafeteria", has_button=True))
m.add_room(Room("Weapons"))
m.add_room(Room("O2"))
m.add_room(Room("Admin", vent_group="A"))
m.add_room(Room("Electrical", vent_group="A"))
m.connect("Cafeteria", "Weapons")
m.connect("Weapons", "O2")
m.connect("O2", "Admin")
m.connect("Admin", "Electrical")

# tasks
t1 = Task(id="t1", name="Swipe Card", room="Admin", is_common=True)
t2 = Task(id="t2", name="Calibrate Distributor", room="Electrical")

events = EventBus()
events.subscribe("*", lambda e: None)  # placeholder
events.subscribe("kill", lambda e: print(f"[KILL] {e.payload}"))
events.subscribe("meeting_started", lambda e: print(f"[MEETING] {e.payload}"))
events.subscribe("meeting_ended", lambda e: print(f"[MEETING END] {e.payload}"))
events.subscribe("ended", lambda e: print(f"[END] {e.payload}"))

game = GameEngine(m, events)

# players
c1 = Crewmate("Alice", "Cafeteria", [t1, t2])
c2 = Crewmate("Bob", "Weapons", [t1])
i1 = Impostor("Eve", "Weapons")

game.add_player(c1)
game.add_player(c2)
game.add_player(i1)
game.start()

# some actions
c1.move_to("Weapons", game)
i1.kill(c1, game)                 # Eve kills Alice in Weapons
c2.move_to("Weapons", game)
c2.report_body(game)              # Bob reports, meeting starts

# votes
mtg = game._current_meeting
c2.vote(i1.id, mtg)               # Bob votes Eve
i1.vote(c2.id, mtg)               # Eve votes Bob
# tie => no ejection
game.end_meeting()

# impostor sabotages
i1.sabotage(game, SabotageType.OXYGEN, targets=["O2", "Admin"], duration=2.0)
time.sleep(2.1)
game.tick()                       # oxygen fails -> impostors win (in this toy demo)
