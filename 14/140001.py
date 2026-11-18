from string import printable

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

'''for i in range(2,100):
    if p(41, i)[-1] == '2' and p(131, i)[-1] == '1':
        print(i)
'''

'''numm = 4**36 + 3 * 4**20 + 4**15 + 2 * 4**7 + 49
print(set(p(numm,16)))'''

'''for i in range(5, 40):
    a = bin(i)[2:]
    if a[-1] == '1' and a[-2] == '1' and a[-3] == '0' and a[-4] == '1':
        print(i)'''

ans = []
for x in range(1,1000):
    numm = 3 * 7**(x+1) + 13 * 7**(x+2) + 31 * 7**(3*x) + 1 * 7**(2*x)
    numm7 = p(numm,7)
    summ = 0
    for i in numm7:
        summ += int(i)
    if summ == 18:
        ans.append(x)
print(min(ans))
