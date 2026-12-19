from itertools import *
from string import printable

cnt = 0
for val in product(printable[:15], repeat = 5):
    val = ''.join(val)
    b = False
    for i in printable[10:15]:
        if val.count(i) >= 2:
            b = True
    if val[0] != '0' and val.count('8') == 1 and b:
        cnt += 1
print(cnt)