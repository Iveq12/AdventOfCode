
from collections import deque
from math import prod


def solve_region(grid):
    rows = len(grid)
    cols = len(grid[0])

    robots = []
    shelters = []

    #znajdujemy pozycje wszystkich robotów i schronien
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                robots.append((r, c))
            elif grid[r][c] == 'S':
                shelters.append((r, c))

    #mozliwe kierunki ruchu
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    #macierz odleglosci robotu do schronienia
    distances = []

    #BFS dla każdego robota
    for start in robots:

        #slownik przechowujący odleglości od robota
        dist = {start: 0}

        #kolejka BFS
        queue = deque([start])

        while queue:
            r, c = queue.popleft()

            #sprawdzam cztery sąsiednie pola
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                #sprawdzam granice mapy
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                #nie mozemy przechodzic przez sciany
                if grid[nr][nc] not in '.@S':
                    continue

                #pomijamy odwiedzone pola
                if (nr, nc) in dist:
                    continue

                #zapisujemy odleglosc do nowego pola
                dist[(nr, nc)] = dist[(r, c)] + 1

                #dodajemy pole do kolejki
                queue.append((nr, nc))

        #zapisujemy odleglosci od robota do kazdego schronienia
        distances.append([
            dist.get(shelter, float('inf'))
            for shelter in shelters
        ])

    #liczba robotow i schronień
    n = len(robots)
    m = len(shelters)

    if n > m:
        return float('inf')

    #DP - przypisujemy roboty do róznych schronień
    #mska bitowa okresla ktore schronienia sa zajęte
    dp = {0: 0}

    for i in range(n):

        #nowe mozliwe stany
        new_dp = {}

        for mask, cost in dp.items():

            #probujemy przypisac robota do każdego schronienia
            for j in range(m):

                #sprawdzamy czy schronienie jest już zajete
                if mask & (1 << j):
                    continue

                #ustawiamy bit oznaczający zajęte schronienie
                new_mask = mask | (1 << j)

                #koszt przypisania robota do schronienia
                new_cost = cost + distances[i][j]

                #zachowujemy najmniejszy koszt dla danego stanu
                if new_cost < new_dp.get(new_mask, float('inf')):
                    new_dp[new_mask] = new_cost

        dp = new_dp

    #zwracamy minimalna sume ruchów
    return min(dp.values())


def solve(data):

    #dzielimy wejscie na osobne regiony
    regions = data.strip().split('\n\n')

    results = []

    #rozwiazujemy każdy region osobno
    for region in regions:
        grid = region.splitlines()

        result = solve_region(grid)
        results.append(result)

    print("Wyniki regionów:", results)

    answer = prod(results)

    print("Odpowiedź:", answer)

    return answer


with open("input.txt", "r") as f:
    data = f.read()

solve(data)
