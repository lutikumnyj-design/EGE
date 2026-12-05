'''from turtle import *

tracer(False)
screensize(2000,2000)
k = 10

left(90)
down()
for i in range(2):
    forward(3*k)
    right(90)
    forward(20*k)
    right(90)
up()
back(8*k)
right(90)
forward(9*k)
left(90)
down()
for i in range(2):
    forward(16*k)
    right(90)
    forward(8*k)
    right(90)

up()
for x in range(-20,22):
    for y in range(-20,22):
        goto(x*k,y*k)
        dot(3, 'red')

done()
update()'''
from string import printable
def p(x, sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]


'''ans = []
for n in range(1,1000):
    n3 = p(n, 3)
    if n%3 == 0:
        n3 += n3[-2:]
    else:
        n3 += p((n3.count('1') + n3.count('2')*2)*3, 3)
    R = int(n3, 3)
    if R > 208 and R%2 != 0:
        ans.append(R)
print(min(ans))'''

'''ans = []
for n in range(1,1000):
    n2 = bin(n)[2:]
    if n % 3 == 0:
        n2 += n2[-3:]
    else:
        n2 += p(n%3*3, 2)
    R = int(n2, 2)
    if 127 <= R <= 139:
        ans.append([n,R])
print(ans)'''

'''numm = 3 * 3125**8 + 2 * 625**7 - 4*625**6 + 3 * 125**5 - 2 * 25**4 - 2025
print(p(numm, 25).count('0'))'''

'''for x in printable[:22]:
    numm1 = int(f"27{x}98876", 22)
    numm2 = int(f"26{x}51", 22)
    numm3 = int(f"711{x}5", 22)
    summ = numm1 + numm2 + numm3
    if summ % 21 == 0:
        print(summ//21)'''

ans = []
for x in range(2030):
    numm = 7 ** 170 + 7**100 - x
    if p(numm, 7).count('0') == 71:
        ans.append(x)
print(max(ans))