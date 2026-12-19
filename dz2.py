from itertools import *
from string import printable

def p(x, sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

ans = []

'''ans = []
for n in range(1, 1000):
    n2 = bin(n)[2:]
    if n % 2 == 0:
        n2 = '10' + n2
    else:
        n2 = '1' + n2 + '01'
    R = int(n2, 2)
    if n >= 17:
        ans.append(R)
print(min(ans))'''

'''ans = []
for x in range(1, 2030):
    numm = 7**170 + 7**100 - x
    if p(numm, 7).count('0') ==  70:
        ans.append(x)
print(max(ans))
'''

'''alph = sorted('СОЛНЦЕ')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if val[0] not in 'НЦ' and val.count('Ц') == 1 and val.count('Н')==1:
        ans.append(pos)
print(max(ans))'''

'''alph = sorted('АПРЕЛЬ')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos%2 != 0 and val[0] not in 'АЛ' and val.count('П') >= 2:
        print(pos)
        break'''
'''cnt = 0
for val in product(printable[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('0') == 1 and val.count('1') <= 2:
        cnt += 1
print(cnt)'''

cnt = 0
for val in product(printable[:7], repeat=6):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for i in val:

        cnt += 1
print(cnt)