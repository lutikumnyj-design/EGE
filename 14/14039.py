from string import printable

def p(x,sys):
    s = ''
    while x:
        s += printable[x%sys]
        x //= sys
    return s[::-1]

'''ans = []
for x in range(1,2031):
    num = 3**100 - x
    cnt = 0
    while num:
        if num % 3 == 0:
            cnt += 1
        num //= 3
    if cnt == 1:
        ans.append(x)
print(max(ans))'''
'''cnt = 0
numm = 2 * 2187**2020 + 729**2021 - 2 * 243**2022 + 81**2023 - 2 * 27**2024 - 6561
for i in p(numm, 27):
    if int(i, 27) > 9:
        cnt += 1
print(cnt)'''

'''cnt = 0
numm = 39 * 121**319 + 46 * 11**913 - 15 * 1331**15 - 1993
while numm:
    if (numm % 121) >= 64 and (numm % 121) <= 104:
        cnt += 1
    numm //= 121
print(cnt)'''

'''ans = []
for x in range(1, 3001):
    numm = 9**150 + 9**30 - x
    if p(numm,9).count('0') == 122:
        ans.append(x)
print(min(ans))'''

'''ans = []
bar = []
for x in range(1,2030):
    numm = p((5**150 + 5**100 - x), 5)
    if numm.count('0') == 54:
        bar.append(x)
print(max(bar))'''





