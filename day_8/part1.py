seed = "vpfbcgqd"
start = 1400
length = 16

n = 1

while len(seed) < start + length - 1:
    #pobiera N znaków od N-tej pozycji.
    krok = seed[n-1:n-1+n]
    #dokleja odwrócony fragment na koniec.
    seed += krok[::-1]
    n += 1
#wycina haslo
password = seed[start-1:start-1+length]

print(password)