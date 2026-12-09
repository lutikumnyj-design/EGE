from turtle import *

screensize(2000,2000)
k = 5
tracer(False)

left(90)
down()

for i in range(3):
    forward(27*k)
    right(90)
    forward(12*k)
    right(90)
up()
forward(4*k)
right(90)
forward(6*k)
left(90)
down()
for i in range(4):
    forward(83*k)
    right(90)
    forward(77*k)
    right(90)

up()

for x in range(0, 13):
    for y in range(0, 28):
        goto(x*k, y*k)
        dot(3, 'red')

print(78*84+13*28-7*24)


update()
done()

ans = []
'''for n in range(1,1000):
    n2 = bin(n)[2:]
    if n2.count('1')%2==0:
        n2 = '10' + n2[2:] + '0'
    else:
        n2 = '11' + n2[2:] + '1'
    R = int(n2, 2)
    if R <= 19:
        ans.append(n)
print(max(ans))'''

from string import printable

def p(x, sys):
    s= ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

'''for n in range(1,1000):
    n3 = p(n, 3)
    if n%3 == 0:
        n3 = '1' + n3 + '02'
    else:
        n3 += p(n%3*5, 3)
        R = int(n3, 3)
    if R >= 177:
        ans.append(n)
print(min(ans))'''

'''numm = 3* 3125**8 + 2 * 625**7- 4 * 625**6 + 3 * 125**5 - 2 * 25**4 - 2025
print(p(numm, 25).count('0'))'''

'''for x in printable[:22]:
    num1 = int(f"12313{x}57", 22)
    num2= int(f"1{x}34561", 22)
    summ = num1 + num2
    if summ%21 == 0:
        print(summ//21)'''

'''for x in range(1,2030):
    numm = 6**2030 + 6**100 - x
    ans.append([p(numm,6).count('0'),x])
print(max(ans))'''