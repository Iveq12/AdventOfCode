liczby = {}

with open("input.txt", "r") as f:
  for linia in f:
    for a in linia.split():
        if a in liczby:
            liczby[a] += 1
        else:
            liczby[a] = 1

posortowane = sorted(liczby.items(), key=lambda x: x[1], reverse=False)
print(int(posortowane[0][0]) * int(posortowane[1][0]) * int(posortowane[2][0]))
