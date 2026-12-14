
# Czasy drukowania poszczegolnych ksztaltow
czasy = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

# Polaczenia kazdego ksztaltu
ksztalty = {
    '|': ['gora', 'dol'],
    '-': ['lewo', 'prawo'],
    'F': ['dol', 'prawo'],
    '7': ['dol', 'lewo'],
    'L': ['gora', 'prawo'],
    'J': ['gora', 'lewo']
}

# Kierunki i kierunki przeciwne
przeciwne = {
    'gora': 'dol',
    'dol': 'gora',
    'lewo': 'prawo',
    'prawo': 'lewo'
}

# Wczytanie planszy
with open("input.txt", "r") as plik:
    plansza = [linia.strip() for linia in plik if linia.strip()]

wysokosc = len(plansza)
szerokosc = len(plansza[0])

# Kazde uszkodzone pole moze miec jeden z szesciu ksztaltow
mozliwe = []

for wiersz in plansza:
    nowy_wiersz = []

    for pole in wiersz:
        if pole == '.':
            nowy_wiersz.append(list(ksztalty.keys()))
        elif pole == '#':
            nowy_wiersz.append([])
        else:
            nowy_wiersz.append([pole])

    mozliwe.append(nowy_wiersz)


# Sprawdzanie sasiadow
kierunki = {
    'gora': (-1, 0),
    'dol': (1, 0),
    'lewo': (0, -1),
    'prawo': (0, 1)
}

zmiana = True

while zmiana:
    zmiana = False

    for w in range(wysokosc):
        for k in range(szerokosc):

            if not mozliwe[w][k]:
                continue

            for kierunek, (dw, dk) in kierunki.items():

                nw = w + dw
                nk = k + dk

                nowe = []

                for ksztalt in mozliwe[w][k]:

                    # Czy aktualny ksztalt laczy sie w tym kierunku?
                    laczy = kierunek in ksztalty[ksztalt]

                    # Sasiednie pole poza plansza
                    if nw < 0 or nw >= wysokosc or nk < 0 or nk >= szerokosc:
                        if not laczy:
                            nowe.append(ksztalt)

                    # Sasiednie pole jest przeszkoda
                    elif plansza[nw][nk] == '#':
                        if not laczy:
                            nowe.append(ksztalt)

                    # Sprawdzamy polaczenie z sasiadem
                    else:
                        for sasiad in mozliwe[nw][nk]:

                            laczy_sasiad = przeciwne[kierunek] in ksztalty[sasiad]

                            if laczy == laczy_sasiad:
                                nowe.append(ksztalt)
                                break

                if nowe != mozliwe[w][k]:
                    mozliwe[w][k] = nowe
                    zmiana = True


# Tworzenie naprawionej planszy i liczenie czasu
wynik = 0
naprawiona = []

for w in range(wysokosc):

    nowy_wiersz = ""

    for k in range(szerokosc):

        if plansza[w][k] == '#':
            nowy_wiersz += '#'

        elif len(mozliwe[w][k]) == 1:

            ksztalt = mozliwe[w][k][0]
            nowy_wiersz += ksztalt

            mnoznik = 1 + w + 1000 * k
            wynik += czasy[ksztalt] * mnoznik

        else:
            nowy_wiersz += '.'

    naprawiona.append(nowy_wiersz)


# Wyswietlenie wynikow
print("Naprawiona plansza:")

for wiersz in naprawiona:
    print(wiersz)

print()
print(wynik)

# Zapis naprawionej planszy do pliku
with open("output.txt", "w") as plik:
    plik.write("\n".join(naprawiona))
