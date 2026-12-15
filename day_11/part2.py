import re

INF = float("inf")
intervals = [(2026, 2026)]  #możliwe wartości acc po ostatniej instrukcji

for line in reversed(open("input.txt").read().splitlines()):
    add, sub, op, y = re.fullmatch(
        r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?",
        line.strip(),
    ).groups()

    #jakie acc przed instrukcją ja uruchamia a jakie pomija
    if op == "<":
        runs, skips = (-INF, int(y) - 1), (int(y), INF)
    elif op == ">":
        runs, skips = (int(y) + 1, INF), (-INF, int(y))
    else:
        runs, skips = (-INF, INF), None

    new = []
    for lo, hi in intervals:
        #cofamy instrukcje jakie acc przed nia dałoby [lo, hi] po niej
        if add:
            a, b = lo - int(add), hi - int(add)
        else:
            a, b = int(sub) - hi, int(sub) - lo
        new.append((max(a, runs[0]), min(b, runs[1])))
        if skips:  # instrukcja pominięta, acc się nie zmienia
            new.append((max(lo, skips[0]), min(hi, skips[1])))

    #sortujemy i scalamy sąsiadujące przedziały
    intervals = []
    for lo, hi in sorted(i for i in new if i[0] <= i[1]):
        if intervals and lo <= intervals[-1][1] + 1:
            intervals[-1] = (intervals[-1][0], max(intervals[-1][1], hi))
        else:
            intervals.append((lo, hi))

print(sum(hi - lo + 1 for lo, hi in intervals))