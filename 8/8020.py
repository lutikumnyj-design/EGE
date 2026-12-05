from itertools import *

ans = []
alph = sorted("КОМПЬЮТЕР")
for pos, val in enumerate(product(alph, repeat=5), start = 1):
    val = ''.join(val)
    if pos%2!=0 and val[0] != 'Ь' and val.count('К') == 2:
       ans.append(pos)
print(max(ans))