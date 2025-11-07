n = int(input("впишіть невід'ємне ціле число: "))
a = []
for i in range(1, n + 1):
    a.append(i)
b = []
c = 0
while len(b) < n:
    for j in range(c):
        b.append(a[c - 1])
    c += 1
print(' '.join(map(str, b)))