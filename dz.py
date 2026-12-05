from string import printable
from itertools import product


def p(x, sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

'''ans = []

for n in range(1,1000):
    n2 = bin(n)[2:]
    if n % 2 == 0:
        n2 += '0'
    else:
        n2 += '1'
    if n2.count('1')%3==0:
        n2 = '11' + n2[2:]
    else:
        n2 = '10' + n2[2:]
    R = int(n2,2)
    if R >= 26:
        ans.append(n)
print(min(ans))'''

'''ans = []
for n in range(1,1000):
    n8 = p(n, 8)
    if (n8.count('0') + n8.count('2') + n8.count('4') + n8.count('6'))%2 != 0:
        n8+='46'
    else:
        n8 = p(n%8*5, 8) + n8
    R = int(n8,8)
    if R == n:
        ans.append(n)
print(min(ans))'''

'''numm = 5**2022 - 2 * 5**1010 + 25**850 + 2500
print(p(numm, 5).count('4'))'''

'''alph = sorted('АВОРТ')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if 'ВОРОТА' in val:
        print(pos)'''

'''alph = sorted('АКЛМНЯ')
for pos, val in enumerate(product(alph, repeat=5), start=1):
    val = ''.join(val)
    if val[:2] == 'КМ':
        print(pos)
        break'''

'''ans = []
alph = sorted('ЯНВАРЬ')
for pos, val in enumerate(product(alph, repeat=5), start=1):
    val = ''.join(val)
    if val[0] != 'Я' and val.count('Ь') <= 1 and 'ЯЯ' not in val:
        ans.append(pos)
print(max(ans))'''

ans = []
alph = sorted('ПОБЕДА')
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos%2==0 and val[0]=='О' and val.count('П')==1 and val.count('О')==1 and val.count('Б')==1 and val.count('Е')==1 and val.count('Д')==1 and val.count('А')==1:
        ans.append(pos)
print(max(ans))