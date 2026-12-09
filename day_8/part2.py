seed = "vpfbcgqd"
start = 100000000001400
length = 16


def get_char(pos):
    while pos >= len(seed):
        n = 1
        while 8 + n * (n + 1) // 2 <= pos:
            n += 1
        previous_length = 8 + (n - 1) * n // 2
        index = pos - previous_length
        pos = 2 * n - 2 - index
    return seed[pos]


password = ""

for pos in range(start - 1, start - 1 + length):
    password += get_char(pos)

print(password)
