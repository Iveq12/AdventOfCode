instr = 0

wzorzec = []

with open("input.txt", "r") as f:
    for line in f:
        linika = line.strip('\n')
        for j in range(1,len(linika)+1):
            wzorzec = [None] * j
            valid = True
            for i in range(len(linika)):
                pozycja = i % j
                znak = linika[i]
                if znak == '?':
                    continue
                elif wzorzec[pozycja] is None:
                    wzorzec[pozycja] = znak
                elif wzorzec[pozycja] != znak:
                    valid = False
                    break
            if valid:
                instr+=j
                break         
print(instr)
