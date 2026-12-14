from ortools.sat.python import cp_model

# kierunki: góra, prawo, dół, lewo
KIERUNKI = [(-1, 0), (0, 1), (1, 0), (0, -1)]

KSZTALTY = {
    (1, 0, 1, 0): "|", (0, 1, 0, 1): "-",
    (0, 1, 1, 0): "F", (0, 0, 1, 1): "7",
    (1, 1, 0, 0): "L", (1, 0, 0, 1): "J",
}
WZORY = {znak: wzor for wzor, znak in KSZTALTY.items()}
CZASY = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

with open("input.txt", encoding="utf-8") as f:
    plansza = [linia.strip() for linia in f if linia.strip()]

wys, szer = len(plansza), len(plansza[0])
pola = [(r, c) for r in range(wys) for c in range(szer) if plansza[r][c] != "#"]
numer = {p: i for i, p in enumerate(pola)}

model = cp_model.CpModel()

# zmienna dla każdego skierowanego łuku między sąsiednimi polami
luki = {}
for (r, c), i in numer.items():
    for dr, dc in KIERUNKI:
        j = numer.get((r + dr, c + dc))
        if j is not None:
            luki[(i, j)] = model.NewBoolVar("")

# jeden wspólny cykl przez wszystkie pola
model.AddCircuit([(i, j, v) for (i, j), v in luki.items()])

# narzucone kształty: połączenie (w dowolną stronę) ma być dokładnie tam, gdzie wskazuje znak
for (r, c), i in numer.items():
    wzor = WZORY.get(plansza[r][c])
    if wzor is None:
        continue
    for d, (dr, dc) in enumerate(KIERUNKI):
        j = numer.get((r + dr, c + dc))
        if j is None:
            if wzor[d]:
                raise ValueError(f"Znak w ({r},{c}) prowadzi w przeszkodę lub poza planszę")
            continue
        model.Add(luki[(i, j)] + luki[(j, i)] == wzor[d])

solver = cp_model.CpSolver()
solver.parameters.num_search_workers = 8
solver.parameters.max_time_in_seconds = 600
status = solver.Solve(model)

if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    raise SystemExit(f"Brak rozwiązania: {solver.StatusName(status)}")

# każdy wybrany łuk i -> j daje połączenie w obu polach
polaczenia = {p: [0, 0, 0, 0] for p in pola}
for (i, j), v in luki.items():
    if solver.Value(v):
        r, c = pola[i]
        nr, nc = pola[j]
        d = KIERUNKI.index((nr - r, nc - c))
        polaczenia[(r, c)][d] = 1
        polaczenia[(nr, nc)][(d + 2) % 4] = 1

suma = 0
for r in range(wys):
    wiersz = ""
    for c in range(szer):
        if plansza[r][c] == "#":
            wiersz += "#"
        else:
            znak = KSZTALTY[tuple(polaczenia[(r, c)])]
            wiersz += znak
            suma += CZASY[znak] * (1 + r + 1000 * c)
    print(wiersz)

print("Czas drukowania:", suma)