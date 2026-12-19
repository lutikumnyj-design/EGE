from string import printable

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x//=sys
    return s[::-1]

'''ans = []
for n in range(1,1000):
    n3 = p(n,3)
    if n %3==0:
        n3 = '1' + n3 + '02'
    else:
        n3+= p(n%3*4,3)
    R = int(n3, 3)
    if R < 199:
        ans.append(n)
print(max(ans))'''

'''from turtle import *

screensize(2000, 2000)
tracer(False)
k = 5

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
for x in range(5,23):
    for y in range(5,17):
        goto(x*k,y*k)
        dot(3, 'red')

update()
done()'''

from itertools import *


'''cnt = 0
for val in product(printable[:9], repeat=5):
    val = ''.join(val)
    if val[0]!='0' and val.count('5')== 1:
        a = 0
        for i in val:
            s = ''
            s = i+i
            if s not in val:
                a += 1
            if a == 5:
                cnt += 1
print(cnt)'''

'''ans = []
alph = sorted('ПЛАНЕР')
for pos, val in enumerate(product(alph, repeat=6), start = 1):
    val = ''.join(val)
    if pos%2!=0 and val.count('П')==0 and val.count("Р")==0 and val.count('А')==2 and val.count("Н")==1:
        ans.append(pos)
print(max(ans))'''
'''ans = []
for x in printable[:29]:
    numm1=int(f'463{x}7921', 29)
    numm2 = int(f'8241{x}153', 29)
    summ = numm1+numm2
    if summ%28==0:
        print(summ//28)'''
