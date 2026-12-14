from collections import deque
from heapq import heappop, heappush
from math import prod

MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def solve(grid):
    find = lambda ch: [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == ch]
    robots, shelters = tuple(find("@")), find("S")

    # BFS od schronów: dist[pole] = ile ruchów do najbliższego schronu
    dist = {s: 0 for s in shelters}
    queue = deque(shelters)
    while queue:
        r, c = queue.popleft()
        for dr, dc in MOVES:
            p = (r + dr, c + dc)
            if grid[p[0]][p[1]] != "#" and p not in dist:
                dist[p] = dist[(r, c)] + 1
                queue.append(p)

    # A*: stan = pozycje wszystkich robotów
    heap = [(0, 0, robots)]
    seen = set()
    while heap:
        _, steps, state = heappop(heap)
        if state in seen:
            continue
        seen.add(state)
        if all(p in shelters for p in state):
            return steps
        for dr, dc in MOVES:
            new = tuple(sorted(
                p if grid[p[0] + dr][p[1] + dc] == "#" else (p[0] + dr, p[1] + dc)
                for p in state
            ))
            if len(set(new)) == len(new):  # scalone roboty odrzucamy
                heappush(heap, (steps + 1 + max(dist[p] for p in new), steps + 1, new))


regions = open("input.txt").read().strip().split("\n\n")
results = [solve(r.splitlines()) for r in regions]
print(results, prod(results))