from itertools import *
from string import printable
'''cnt=0
for val in product('ВИШНЯ', repeat=6):
    val = ''.join(val)
    if val.count('В')<= 1 and val[0]!='Ш' and val[-1] not in 'ИЯ':
        cnt += 1
print(cnt)'''

'''cnt = 0
for val in product('ШКОЛА', repeat=3):
    val = ''.join(val)
    if val.count('К')==1:
        cnt+=1
print(cnt)'''

'''cnt = 0
for val in product(printable[:9], repeat=7):
    val = ''.join(val)
    if val[0]!='0' and val.count('8')==1 and val[0] not in printable[1:9:2] and val[-1] not in printable[0:9:2]:
        cnt+=1
print(cnt)'''

'''cnt = 0
for val in product(printable[:16], repeat = 3):
    val = ''.join(val)
    if val[0]!='0' and len(set(val)) == 3:
        for i in printable[0:16:2]:
            val= val.replace(i,'*')
        for i in printable[1:16:2]:
            val = val.replace(i,'!')
        if '**' not in val and "!!" not in val:
            cnt += 1
print(cnt)'''

cnt = 0
for val in product(printable[:6], repeat = 6):
    val = ''.join(val)
    if val.count('2') == 1 and val[0]!= '0':
        for i in printable[1:6:2]:
            val = val.replace(i,'*')
        if '*2' not in val and '2*' not in val:
            cnt += 1
print(cnt)