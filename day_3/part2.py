las = set()

with open("input.txt", "r") as f:
    for y, line in enumerate(f):
        for x, c in enumerate(line):
            if c == '#':
                las.add((x, y))

squares = 0

for (x1, y1) in las:
    for (x2, y2) in las:
        if (x1, y1) == (x2, y2):
            continue

        dx = x2 - x1
        dy = y2 - y1

        if (x2 - dy, y2 + dx) in las and (x1 - dy, y1 + dx) in las:
            squares += 1

print(squares // 4)