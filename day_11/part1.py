import re

acc = 2026
for line in open("input.txt"):
    add, sub, op, y = re.fullmatch(
        r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?",
        line.strip(),
    ).groups()

    if op == "<" and not acc < int(y):
        continue
    if op == ">" and not acc > int(y):
        continue

    acc = acc + int(add) if add else int(sub) - acc

print(acc)