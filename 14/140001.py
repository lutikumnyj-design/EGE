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

'''ans = []
for x in range(1,1000):
    numm = 3 * 7**(x+1) + 13 * 7**(x+2) + 31 * 7**(3*x) + 1 * 7**(2*x)
    numm7 = p(numm,7)
    summ = 0
    for i in numm7:
        summ += int(i)
    if summ == 18:
        ans.append(x)
print(min(ans))'''

'''cnt = 0
numm = p(2 * 2187**567 + 729**566 - 2 * 243**565 + 81**564 - 2 * 27**563 - 6561, 27)
for i in numm:
    if int(i, 27) > 9:
        cnt += 1
print(cnt)'''



'''for x in printable[:22]:
    numm1 = int(f'27{x}98966', 22)
    numm2 = int(f'26{x}33', 22)
    numm3 = int(f'522{x}5', 22)
    summ = numm1 + numm2 + numm3
    if summ % 21 == 0:
        print(summ//21)'''


'''for y in range(3000):
    numm = p(9* 11**210 + 8 * 11**150 - y, 11)
    if numm.count('0') == 60:
        print(y)'''

'''ans = []
for x in range(1,2030):
    numm = p(2**2025 + 2**2024 - 2**2021 - x, 4)
    ans.append([numm.count('0'), x])
print(max(ans))'''

'''ans = []
for x in range(1,2030):
    numm = p(3**100 - x, 3)
    ans.append([numm.count('0'), x])
print(max(ans))
'''



