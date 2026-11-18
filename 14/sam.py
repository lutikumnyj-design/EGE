from string import printable
from math import *

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

'''L = 1024*960
i = ceil(log2(8192))
n = 160
v = 14680064
t = (L*i*n)/v
print(t)'''

'''L = 110
N = 10 + 1020
i = ceil(log2(N))
I = ceil(( i*L)/8)
print((I*32768)/1024)'''

'''ans = []
for n in range(1,1000):
    n3 = p(n,3)
    summ = 0
    for i in n3:
        summ += int(i)
    if summ % 3 == 0:
        n3 += '212'
    else:
        n3 += p(summ*2, 3)
    R = int(n3,3)
    if R > 490:
        ans.append(R)
print(min(ans))'''


'''numm = 729**8 - 3**18 + 85
print(p(numm, 9).count('0'))'''

numm = 283**382 + 9**15 + 2**3
print(abs(p(numm,14).count('b')-p(numm,14).count('c')))