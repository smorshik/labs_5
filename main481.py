n = input('впишіть слова через кому:')
n = n.split(',')
sorted_n = sorted(n)[::-1]
print(' '.join(sorted_n))