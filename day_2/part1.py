tab = ["r","o","y","g","b","v"]

place = "r"
walked = 0

with open("input.txt", "r") as f:
    for line in f:
        for c in line:
            mov = tab.index(c)
            start = tab.index(place)
            #powrót na start listy bo robot sie nie cofa
            val = (mov - start)%6
            if val == 0:
                val = 6
            walked += val
            place = c

print(walked)