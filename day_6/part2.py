from collections import deque

#algorytm BFS użyłem w tym zadaniu

corners = []

def BFS(start, graf):
    q = deque()
    odleglosci = {}
    odleglosci[start] = 0
    q.append(start)
    while q:
        aktualne = q.popleft()
        for sasiad in graf[aktualne]:
            if sasiad not in odleglosci:
                odleglosci[sasiad] = odleglosci[aktualne] + 1
                q.append(sasiad)
    return odleglosci


graf = {}
odwiedzone = set()
ids = [1,2,3]



with open("input.txt", "r") as f:
    for element in f:
        linika = element.strip().split("-")

        numer = int(linika[0])
        sasiedzi = linika[1].split(",")

        if numer not in graf:
            graf[numer] = []

        for i in sasiedzi:
            i = int(i)

            if i not in graf:
                graf[i] = []

            graf[numer].append(i)
            graf[i].append(numer)



wyniki = []
mkasimum = []

for k, v in graf.items():
    if len(set(v)) == 2:
        corners.append(k)

for rog in corners:
    wyniki.append(BFS(rog, graf))


for i in corners:
    print([wyniki[0][i], wyniki[1][i], wyniki[2][i], wyniki[3][i]])


A = corners[0]
B = corners[3]
C = corners[2]

pozycje = {}

for w in graf:
    dA = wyniki[0][w]
    dB = wyniki[3][w]
    dC = wyniki[2][w]
    
    x = (dA - dB + 40) // 2
    y = (dA - dC + 40) // 2
    
    if w in [1, 2, 3, 2026]:
        print(w, x, y)
    pozycje[w] = (x, y)

warianty = [
    lambda x, y: (x, y),
    lambda x, y: (x, 40-y),
    lambda x, y: (40-x, y),
    lambda x, y: (40-x, 40-y),
    lambda x, y: (y, x),
    lambda x, y: (y, 40-x),
    lambda x, y: (40-y, x),
    lambda x, y: (40-y, 40-x)
]

for nr, wariant in enumerate(warianty):
    x1, y1 = wariant(*pozycje[1])
    x2, y2 = wariant(*pozycje[2])
    x3, y3 = wariant(*pozycje[3])

    przesuniecie_x = 47 - x1
    przesuniecie_y = 30 - y1

    if (x2 + przesuniecie_x, y2 + przesuniecie_y) == (29, 59) and \
       (x3 + przesuniecie_x, y3 + przesuniecie_y) == (56, 35):

        x2026, y2026 = wariant(*pozycje[2026])

        print("Znaleziony wariant:", nr)
        print("Światło 2026:",
              x2026 + przesuniecie_x,
              y2026 + przesuniecie_y)

print(len(graf))
#1681 sqrt(1681) = 41 cvzyli mam siatke o wymiarach 41x41




"""
for rog in ids:
    wyniki.append(BFS(rog, graf))


solutions1 = []
solutions2 = []
solutions3 = []

valid_solutions = []

for x in range(47 - 39, 47 + 39 + 1):
    rem = 39 - abs(x - 47)
    if rem == 0:
        solutions1.append((x, 30))
    else:
        solutions1.append((x, 30 + rem))
        solutions1.append((x, 30 - rem))

for x in range(56 - 43, 56 + 43 + 1):
    rem = 43 - abs(x - 56)
    if rem == 0:
        solutions2.append((x, 35))
    else:
        solutions2.append((x, 35 + rem))
        solutions2.append((x, 35 - rem))

for x in range(29 - 12, 29 + 12 + 1):
    rem = 12 - abs(x - 29)
    if rem == 0:
        solutions3.append((x, 59))
    else:
        solutions3.append((x, 59 + rem))
        solutions3.append((x, 59 - rem))

for punkt in solutions1:
    if punkt in solutions2 and punkt in solutions3:
        valid_solutions.append(punkt)

print(valid_solutions)
print(graf[2026])


for sasiad in graf[2026]:
    print(
        sasiad,
        wyniki[0][sasiad],
        wyniki[1][sasiad],
        wyniki[2][sasiad]
    )
"""