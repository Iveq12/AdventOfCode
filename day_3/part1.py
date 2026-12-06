list = []

positionY = 0

with open("input.txt", "r") as f:
    for line in f:
        list.append([])
        positionX = 0
        for c in line:
            if c == '#':
                list[positionY].append(positionX)
            positionX += 1
        positionY += 1

print(list)

square = 0

for linia in range(len(list)):
    for element in range(len(list[linia])):
        for j in range(element +1, len(list[linia])):
            bok = list[linia][j] - list[linia][element]
            if linia + bok >= len(list):
                continue
            if list[linia][element] in list[linia+bok] and list[linia][j] in list[linia+bok]:
                square += 1
print(square)