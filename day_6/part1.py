from collections import deque

#algorytm BFS użyłem w tym zadaniu

graf = {}
odwiedzone = set()
q = deque()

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
                graf[numer].append(i)
            if numer not in graf:
                graf.append(numer)
            




print(graf)
