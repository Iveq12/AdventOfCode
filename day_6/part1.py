from collections import deque

#algorytm BFS użyłem w tym zadaniu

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
corners = []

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

for k,v in graf.items():
    if len(v) == 2:
        corners.append(k)


wyniki = []
mkasimum = []

for rog in corners:
    wyniki.append(BFS(rog, graf))


minimum = float("inf")
center = None

for wierzcholek in graf:
    odleglosci = [
            wyniki[0][wierzcholek],
            wyniki[1][wierzcholek],
            wyniki[2][wierzcholek],
            wyniki[3][wierzcholek]
        ]
    maksimum = max(odleglosci)
    if maksimum < minimum:
        minimum = maksimum
        center = wierzcholek



print(center)

print(len(graf))#1681 sqrt(1681) = 41 cvzyli mam siatke o wymiarach 41x41