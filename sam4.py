from itertools import *
from string import printable

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

ans = []

'''cnt = 0
for val in product('БЕРСК', repeat = 5):
    cnt += 1
for val2 in product('БЕРСК', repeat = 6):
    cnt += 1
for val3 in product('БЕРСК', repeat = 7):
    cnt += 1
print(cnt)'''

'''cnt = 0
for val in product('МОЛЬ', repeat = 5):
   val = ''.join(val)
   val =val.replace('М', '*')
   val = val.replace('Л', '*')
   if '*Ь' in val and val[0]!='Ь':
       cnt += 1
print(cnt)'''

'''for n in range(1,1000):
    n9 = p(n, 9)
    if n9[0]=='7':
        n9 = n9.replace('6', '*')
        n9 = n9.replace('3', '6')
        n9 = n9.replace('*', '3')
        n9 = '34' + n9
    else:
        n9 += '45'
        n9 = '3' + n9[1:]
    R = int(n9, 9)
    if R < 2876:
        ans.append(n)
print(max(ans))'''

'''for x in printable[:35]:
    kv = 0
    numm = int(f'6{x}qr{x}', 35)
    numm1 = int(f'{x}59sh', 35)
    numm2 = int(f'ph{x}69yw', 35)
    summ = str(numm + numm1 + numm2)
    for i in '0123456789':
        ans.append([summ.count(i), i])
        k = max(ans, key = ans.count)
    if summ % (max(ans)[1]**2) == 0:
        print(summ//(int(max(ans)[1])**2))'''

'''for p in range(28,35):
    for s in range(9, 35):
        numm = int('r4',p-1)
        numm2 = int('b0', s+2)
        numm3 = int('t3nk4', p)
        summ = numm + numm2 + numm3
        if summ ==  23593399:
            print(p*s)'''

'''alph = sorted('ЯНВАРЬ')
for pos, val in enumerate(product(alph, repeat = 5), start = 1):
    val = ''.join(val)
    if val[0] != 'Я' and val.count('Ь') <= 1 and 'ЯЯ' not  in val:
        ans.append(pos)
print(max(ans))'''