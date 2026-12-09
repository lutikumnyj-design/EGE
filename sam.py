from turtle import *
from string import printable

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]
'''ans = []

for n in range(1,1000):
    n2 = bin(n)[2:]
    if n2.count('1')%2==0:
        n2 = '11' + n2[2:] + '1'
    else:
        if n2.count('0') < n2.count('1'):
            n2 += '0'
        else:
            n2 += '1'
    R = int(n2,2)
    if R > 271:
        ans.append(n)
print(min(ans))'''

'''k = 8

screensize(2000,2000)
tracer(False)

left(90)
down()

for i in range(8):
    forward(16*k)
    right(90)
    forward(22*k)
    right(90)
up()
forward(5*k)
right(90)
forward(5*k)
left(90)
down()
for i in range(8):
    forward(52*k)
    right(90)
    forward(77*k)
    right(90)

up()
for x in range(0,83):
    for y in range(0,58):
        goto(x*k,y*k)
        dot(3,'red')
done()
update()'''

from math import *

'''for n in range(1,1000):
    L = 3840*2160
    i = 20
    I = ceil(i*L/8)
    L2 = 1280*720
    i2 = ceil(log2(n))
    I2 = ceil(i2*L2/8)
    if 120*I/1024 - 120*I2/1024 == 2322000:
        print(n)'''

'''for L in range(1,1000):
    N = 52+10+972
    i = ceil(log2(N))
    I = ceil(L*i/8)
    if I*2048/1024 > 172:
        print(L)
        break'''

'''numm = 3 * 3125**8 + 2*625**7 - 4*625**6 + 3*125**5 - 2*25**4 - 2025
print(p(numm,25).count('0'))'''

'''for x in printable[:25]:
    numm1 = int(f'a4{x}7f2', 25)
    numm2 = int(f'n{x}g5{x}h', 25)
    numm3 = int(f'74{x}m26', 25)
    summ = numm1 + numm2 + numm3
    if summ % 24 == 0:
        print(summ//24)'''

'''ans = []
for x in range(1,2030):
    numm = 7**100 + 7**100 - x
    ans.append([p(numm,7).count('0'), x])
print(max(ans))'''



t = 150
i = 10
f = 30000
v = t*i*f*2
q = 140000
f2 = 30 + 15
i2 = i/5
t2 = t/3
v2 = t2*f2*i2
print((12*v/140000 - 12*v2/140000)/60/60)


