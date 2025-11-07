n = input('впишіть список цілих чисел через пробіл які не повторюються:')
n = n.split()
n = list(map(int, n))
b = n.index(max(n))
a = n.index(min(n))
n[a], n[b] = n[b], n[a]
print(' '.join(map(str, n)))
