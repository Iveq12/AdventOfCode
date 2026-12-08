import itertools

buttons = []

ekran = 0

def ButtonsAction(opcja: str, ekran: int) -> int:

    if opcja == "[0->2]":
        ekran = int(str(ekran).replace("0", "2"))
    elif opcja == "[bksp]":
        s = str(ekran)[:-1]
        if s and s != "-" :
            ekran = int(s)
        else:
            ekran = 0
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

osiagalne_liczby = []

for click in range(1, 4):
    for pharse in itertools.product(buttons, repeat = click):
        ekran = 0
        for button in pharse:
            ekran = ButtonsAction(button, ekran)
        if ekran in osiagalne_liczby:
            osiagalne_liczby
        else:
            osiagalne_liczby.append(ekran)



print(sum(osiagalne_liczby))