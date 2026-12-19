from itertools import *
from string import printable

def p(x, sys):
    s = ''
    while x:
        s += printable[x%sys]
        x//=sys
    return s[::-1]

cnt = 0
alph = sorted('ЦВЕТОК')
for pos, val in enumerate(product(alph, repeat=6), start = 1):
    val = ''.join(val)
    if pos%2 != 0 and val.count('В')==0 and val.count('Е')==0 and val.count('К')==0 and val.count('Т')==2 and val.count('Ц')==1:
        cnt += 1
print(cnt)

'''cnt = 0
for val in product('ДГИАШЭ', repeat=5):
    val = ''.join(val)
    if val[0] not in 'ИАЭ' and val[-1] not in 'ДГШ':
        cnt += 1
print(cnt)'''


'''cnt = 0
for val in product(printable[:7], repeat = 7):
    val = ''.join(val)
    if val[0]!= '0':
        a = 0
        for i in val:
            if int(i)%2==0:
                a += 1
        if a == 2:
            cnt += 1
print(cnt)'''

'''ans = []
for n in range(1,1000):
    n2 = bin(n)[2:]
    if n%2==0:
        n2 = '10' + n2
    else:
        n2 = '1' + n2 + '01'
    R = int(n2,2)
    if R >= 190:
        ans.append(n)
print(min(ans))'''

'''numm = 2*729**1021 - 2 * 243**1022 + 81**1023 - 2 * 27**1024 - 1025
print(p(numm, 3).count('0'))'''

'''for x in printable[:29]:
    numm1 = int(f'923{x}874', 29)
    numm2 = int(f'524{x}6152', 29)
    summ = numm1 + numm2
    if summ % 28 == 0:
        print(summ//28)'''

'''ans = []
for x in range(1,27000):
    numm = 3 * 27**9 + 2 * 27**6 + 27**3 - x
    if p(numm, 27).count('0') == 6:
        ans.append(x)
print(min(ans))'''