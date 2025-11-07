a = int(input('впишіть перше ціле число: '))
b = int(input('впишіть друге ціле число: '))
for i in range(0, a):
    for j in range(0, b):
        print(i * j, end=' ')
    print()