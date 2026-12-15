import heapq
from collections import defaultdict, deque
from itertools import combinations

START = "T"
EXPANSIONS = 8
SIDES = ("top", "bottom", "left", "right")
DIRS = ((0, 1), (0, -1), (1, 0), (-1, 0))


def parse_rooms(text):
    lines = text.splitlines()
    rooms = {}
    i = 0

    while i < len(lines):
        if not lines[i].startswith("Room"):
            i += 1
            continue

        name = lines[i].split('"')[1]
        i += 1
        grids = []

        for _ in range(2):
            while i < len(lines) and not lines[i].strip():
                i += 1

            size = len(lines[i].strip())
            grids.append([line.strip() for line in lines[i:i + size]])
            i += size

        rooms[name] = dict(zip(("recursive", "mundane"), grids))

    return rooms


def entrances(grid):
    n = len(grid)
    return {
        "top": (0, grid[0].index(".")),
        "bottom": (n - 1, grid[-1].index(".")),
        "left": (next(r for r in range(n) if grid[r][0] == "."), 0),
        "right": (next(r for r in range(n) if grid[r][-1] == "."), n - 1)
    }


def bfs(grid, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        x, y = queue.popleft()

        for dx, dy in DIRS:
            p = (x + dx, y + dy)
            if (0 <= p[0] < len(grid) and
                0 <= p[1] < len(grid[0]) and
                grid[p[0]][p[1]] == "." and p not in distances):
                distances[p] = distances[(x, y)] + 1
                queue.append(p)

    return distances


def room_distances(grid):
    points = entrances(grid)
    return {
        a: {b: bfs(grid, p).get(q) for b, q in points.items()}
        for a, p in points.items()
    }


def build_graph(grid, distances):
    graph = defaultdict(list)
    rows, cols = len(grid), len(grid[0])

    def connect(a, b, cost):
        graph[a].append((b, cost))
        graph[b].append((a, cost))

    for r in range(rows):
        for c in range(cols):
            d = distances[grid[r][c]]

            for a, b in combinations(SIDES, 2):
                if d[a][b] is not None:
                    connect((r, c, a), (r, c, b), d[a][b])

            if c + 1 < cols:
                connect((r, c, "right"), (r, c + 1, "left"), 1)

            if r + 1 < rows:
                connect((r, c, "bottom"), (r + 1, c, "top"), 1)

    return graph


def dijkstra(graph, sources):
    distances = {p: 0 for p in sources}
    queue = [(0, p) for p in sources]
    heapq.heapify(queue)

    while queue:
        cost, node = heapq.heappop(queue)

        if cost != distances[node]:
            continue

        for neighbor, weight in graph[node]:
            new_cost = cost + weight

            if new_cost < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_cost
                heapq.heappush(queue, (new_cost, neighbor))

    return distances


def next_level(grid, distances):
    rows, cols = len(grid), len(grid[0])
    graph = build_graph(grid, distances)

    boundary = {
        "top": [(0, c, "top") for c in range(cols)],
        "bottom": [(rows - 1, c, "bottom") for c in range(cols)],
        "left": [(r, 0, "left") for r in range(rows)],
        "right": [(r, cols - 1, "right") for r in range(rows)]
    }

    result = {}

    for start in SIDES:
        d = dijkstra(graph, boundary[start])
        result[start] = {}

        for end in SIDES:
            values = [d[p] for p in boundary[end] if p in d]
            result[start][end] = min(values, default=None)

    return result


def solve(rooms):
    level = {name: room_distances(room["mundane"])
             for name, room in rooms.items()}

    for _ in range(EXPANSIONS + 1):
        level = {
            name: next_level(room["recursive"], level)
            for name, room in rooms.items()
        }

    return level[START]["left"]["right"]


with open("input.txt") as f:
    rooms = parse_rooms(f.read())

print(f"Wynik: {solve(rooms)}")
