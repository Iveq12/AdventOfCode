from collections import deque

buttons = []

def ButtonsAction(opcja: str, ekran: int) -> int:

    if opcja == "[0->2]":
        ekran = int(str(ekran).replace("0", "2"))

    elif opcja == "[bksp]":
        s = str(ekran)[:-1]
        ekran = int(s) if s else 0

    elif opcja == "[4]":
        ekran = int(str(ekran) + "4")

    elif opcja == "[oct]":
        ekran = int(oct(ekran).replace("0o", ""))

    elif opcja == "[1->9]":
        ekran = int(str(ekran).replace("1", "9"))

    elif opcja == "[/2]":
        ekran = ekran // 2

    elif opcja == "[*8]":
        ekran = ekran * 8

    elif opcja == "[*5]":
        ekran = ekran * 5

    elif opcja == "[9]":
        ekran = int(str(ekran) + "9")

    return ekran


with open("input.txt", "r") as f:
    buttons = f.read().split()


odwiedzone = {0}
kolejka = deque([0])

while kolejka:

    ekran = kolejka.popleft()

    for button in buttons:

        nowy_ekran = ButtonsAction(button, ekran)

        if nowy_ekran > 9999:
            nowy_ekran = ekran

        if nowy_ekran not in odwiedzone:
            odwiedzone.add(nowy_ekran)
            kolejka.append(nowy_ekran)


print(sum(odwiedzone))