n = input('впишіть цілі числа через пробіл:')
n = n.split()
a = 0
b = 1
while b < len(n):
    if int(n[b]) > int(n[a]):
        print(n[b], end=' ')
    a += 1
    b += 1

