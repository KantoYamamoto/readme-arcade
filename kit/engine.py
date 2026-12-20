"""Parse small text maps and enumerate the playable states in stable order."""
from collections import deque
from dataclasses import dataclass

DIRECTIONS = {"Left": (-1, 0), "Up": (0, -1), "Down": (0, 1), "Right": (1, 0)}
MAX_SEARCH = 4096
MAX_BOARDS = 100


def require(ok, message):
    if not ok:
        raise ValueError(message)


def add(p, v):
    return p[0] + v[0], p[1] + v[1]


def find(rows, mark):
    return {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == mark}


def one(rows, mark):
    points = find(rows, mark)
    require(len(points) == 1, f"Expected exactly one {mark}")
    return points.pop()


@dataclass(frozen=True)
class State:
    mouse: tuple
    boxes: frozenset = frozenset()
    filled: frozenset = frozenset()
    day: bool = False


class Crate:
    title = "Crate Crossing"

    def __init__(self, rows):
        require(3 <= len(rows) <= 10, "Use 3–10 rows")
        self.width, self.height = len(rows[0]), len(rows)
        require(3 <= self.width <= 14, "Use 3–14 columns")
        for i, row in enumerate(rows):
            require(len(row) == self.width, f"Row {i + 1} has the wrong length")
            require(set(row) <= set("#.MB~GL"), f"Unknown tile in row {i + 1}")
            require(row[0] == row[-1] == "#", "Close the sides with walls")
        require(set(rows[0] + rows[-1]) == {"#"}, "Close the top and bottom with walls")
        self.sources = find(rows, "L")
        self.walls = find(rows, "#") | self.sources
        self.water = find(rows, "~")
        self.goal = one(rows, "G")
        self.start = State(one(rows, "M"), frozenset(find(rows, "B")))
        require(len(self.start.boxes) <= 3, "Use at most three crates")
        require(self.start.mouse not in self.beams(self.start.boxes), "Start inside a laser")

    def beams(self, boxes):
        lit = set()
        for x, y in self.sources:
            y += 1
            while (x, y) not in self.walls and (x, y) not in boxes:
                lit.add((x, y))
                y += 1
        return lit

    def moves(self, s):
        for key, delta in DIRECTIONS.items():
            p = add(s.mouse, delta)
            boxes, filled = s.boxes, s.filled
            if p in self.walls:
                continue
            if p in boxes:
                target = add(p, delta)
                if target in self.walls or target in boxes:
                    continue
                boxes = boxes - {p}
                if target in self.water - filled:
                    filled = filled | {target}
                else:
                    boxes = boxes | {target}
            if p in self.beams(boxes):
                yield key, "laser"
            elif p in self.water - filled:
                yield key, "water"
            elif p == self.goal:
                yield key, "win"
            else:
                yield key, State(p, boxes, filled)


class Rift:
    title = "Time Rift"

    def __init__(self, lines):
        require(lines.count("---") == 1, "Separate night and day with one --- line")
        cut = lines.index("---")
        self.maps = (lines[:cut], lines[cut + 1:])
        require(1 <= cut <= 11 and cut % 2 and len(self.maps[1]) == cut,
                "Use two maps of the same odd height up to 11")
        w = len(lines[0])
        require(1 <= w <= 15 and w % 2, "Use an odd width up to 15")
        self.width, self.height = (w + 1) // 2, (cut + 1) // 2
        for rows in self.maps:
            for y, row in enumerate(rows):
                require(len(row) <= w, f"Row {y + 1} too long")
                row = rows[y] = row.ljust(w)
                for x, c in enumerate(row):
                    valid = (("oMG", "- ."), ("| .", " ."))[y % 2][x % 2]
                    require(c in valid, f"Invalid island or bridge at {x + 1},{y + 1}")
            for mark in "MG":
                require(one(rows, mark) == one(self.maps[0], mark), f"Keep {mark} in place")
        self.start = State(one(lines[:cut], "M"))
        self.goal = one(lines[:cut], "G")

    def moves(self, s):
        x, y = s.mouse
        for key, delta in DIRECTIONS.items():
            i, j = add(s.mouse, delta)
            if 0 <= i < 2*self.width-1 and 0 <= j < 2*self.height-1:
                if self.maps[s.day][j][i] in "-|":
                    p = add((i, j), delta)
                    yield key, "win" if p == self.goal else State(p, day=s.day)
        yield "Shift", State((x, y), day=not s.day)


def parse(text):
    lines = text.splitlines()
    require(lines and lines[0] in ("crate", "rift"), "First line must be crate or rift")
    return (Crate if lines[0] == "crate" else Rift)(lines[1:])


def solve(game):
    # BFS order also assigns stable anchor IDs. Terminal strings are result screens.
    paths = {game.start: ()}
    edges, parents = {}, {}
    queue = deque([game.start])
    while queue:
        state = queue.popleft()
        edges[state] = dict(game.moves(state))
        for key, target in edges[state].items():
            parents.setdefault(target, set()).add(state)
            if target not in paths:
                require(len(paths) < MAX_SEARCH, "Search limit reached. Reduce open space or crates")
                paths[target] = paths[state] + (key,)
                if isinstance(target, State):
                    queue.append(target)
    require("win" in paths, "Unsolvable stage. No route to the cheese")
    # A push into an irreversible dead end gets a retry screen.
    safe = {"win"}
    queue = deque(safe)
    while queue:
        for parent in parents.get(queue.popleft(), ()):
            if parent not in safe:
                safe.add(parent)
                queue.append(parent)
    require(len(safe) - 1 <= MAX_BOARDS, "Over 100 playable boards. Simplify the map")
    boards = {}
    for state, row in edges.items():
        if state in safe:
            boards[state] = {k: "stuck" if isinstance(v, State) and v not in safe else v
                             for k, v in row.items()}
    return boards, paths["win"]
