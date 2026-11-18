from string import printable

def p(x,sys):
    s = ''
    while x:
        s += str(x%sys)
        x //= sys
    return s[::-1]

'''numm = 16**820 - 2**761 + 14
print(p(numm,4).count('0'))'''

'''numm = 51 * 7**12 - 7**3 - 22
summ = 0
for i in p(numm,7):
    summ += int(i)
print(summ)'''

numm = 3 * 4**38 + 2 * 4**23 + 4**20 + 3 * 4**5 + 2 * 4**4 + 1
print(hex(numm)[2:].count('0'))
