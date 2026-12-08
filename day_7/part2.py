wiersze = [l.split() for l in open("input.txt") if l.strip()]


def rownanie(s, dim):
    if s[2] == "at":
        czlony, c = [(s[0], 1)], s[3]
    elif s[2] == "between":
        czlony, c = [(s[0], 2), (s[3], -1), (s[5], -1)], "0,0"
    else:
        czlony, c = [(s[0], 1), (s[4], -1)], s[2]
    row = {}
    for v, k in czlony:
        row[v] = row.get(v, 0) + k
    return row, int(c.split(",")[dim])


def upros(row, c, piv):
    while True:
        v = next((v for v in row if v in piv), None)
        if v is None:
            return row, c
        k = row[v]
        prow, pc = piv[v]
        for u, a in prow.items():
            row[u] = row.get(u, 0) - k * a
        row = {u: a for u, a in row.items() if abs(a) > 1e-9}
        c -= k * pc


def rozwiaz(dim):
    piv = {}
    for s in wiersze:
        row, c = upros(*rownanie(s, dim), piv)
        if row:
            v = next(iter(row))
            k = row[v]
            piv[v] = ({u: a / k for u, a in row.items()}, c / k)
    return -upros({"X": 1}, 0, piv)[1]


print(round(rozwiaz(0)), round(rozwiaz(1)))