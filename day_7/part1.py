wspolrzedne = {}
instrukcje = []

with open("input.txt", "r") as f:
    for line in f:
        slowa = line.split()

        if not slowa:
            continue

        instrukcje.append(slowa)

        if slowa[0] == "SHOVEL":
            wspolrzedne["SHOVEL"] = None


while wspolrzedne["SHOVEL"] is None:

    zmiana = False

    for slowa in instrukcje:

        nazwa = slowa[0]

        if nazwa in wspolrzedne and wspolrzedne[nazwa] is not None:
            continue

        if slowa[2] == "at":
            a, b = map(int, slowa[3].split(","))
            wspolrzedne[nazwa] = (a, b)
            zmiana = True

        elif slowa[2] == "between":
            a = slowa[3]
            b = slowa[5]

            if a in wspolrzedne and b in wspolrzedne:
                if wspolrzedne[a] is not None and wspolrzedne[b] is not None:

                    x = (wspolrzedne[a][0] + wspolrzedne[b][0]) / 2
                    y = (wspolrzedne[a][1] + wspolrzedne[b][1]) / 2

                    wspolrzedne[nazwa] = (x, y)
                    zmiana = True

        elif slowa[3] == "from":
            dx, dy = map(int, slowa[2].split(","))
            baza = slowa[4]

            if baza in wspolrzedne and wspolrzedne[baza] is not None:

                x = wspolrzedne[baza][0] + dx
                y = wspolrzedne[baza][1] + dy

                wspolrzedne[nazwa] = (x, y)
                zmiana = True


print(wspolrzedne.get("SHOVEL"))
