a = input('впишіть числа для масиву через пробіл, розділяючи рядки комами: ')
a = a.split(',')
v = []

for i in a:
    v.append(list(map(int, i.split())))

n = len(v)

summ_rows = [sum(row) for row in v]
summ_cols = [sum(v[i][j] for i in range(n)) for j in range(n)]
summ_diag1 = sum(v[i][i] for i in range(n))
summ_diag2 = sum(v[i][n-1-i] for i in range(n))

target = summ_rows[0]
is_magic = (all(s == target for s in summ_rows) and
            all(s == target for s in summ_cols) and
            summ_diag1 == target and
            summ_diag2 == target)
print('True' if is_magic else 'False')