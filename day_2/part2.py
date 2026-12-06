tab = ["r","o","y","g","b","v"]

numb = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}

wyn = []

place = "r"

walked = 0

best = 0
best_color = None

with open("input.txt", "r") as f:
    for line in f:
        numb["r"] = line.count("r")
        numb["o"] = line.count("o")
        numb["y"] = line.count("y")
        numb["g"] = line.count("g")
        numb["b"] = line.count("b")
        numb["v"] = line.count("v")


total = sum(numb.values())

for a in range(total):
    best = 0
    best_color = None

    for i in numb:
        if numb[i] > 0:
            start = tab.index(place)
            mov = tab.index(i)
            val = (mov - start) % 6

            if val == 0:
                val = 6

            if val > best:
                best = val
                best_color = i

    walked += best
    numb[best_color] -= 1
    place = best_color

print(walked)
