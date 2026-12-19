from itertools import *
from string import printable

cnt = 0
'''for val in set(permutations('ЛЕВИОСА', r =7 )):
    val = ''.join(val)
    print(val)
    if val[0] not in 'ЕИОА' and val[4] not in 'ЛВС':
        cnt+= 1
print(cnt)'''

'''cnt = 0
for val in set(permutations('ЗАПИСЬ', r = 6)):
    val = ''.join(val)
    for i in 'АИ':
        val = val.replace(i, '*')
    if '*Ь' not in val and val[0]!='Ь':
        cnt+= 1
print(cnt)'''

'''cnt = 0
for val in set(permutations('ПРОБНИК', r = 7)):
    val = ''.join(val)
    for i in 'ОИ':
        val = val.replace(i, '*')
    for i in 'ПРБНК':
        val = val.replace(i, '!')
    if val[0] == '!' and val[-1] == '!' and '**' not in val:
        cnt+= 1
print(cnt)'''

'''cnt = 0
for val in set(permutations(printable[:10], r = 6)):
    val = ''.join(val)
    if val[0]!='0' and int(val)%4==0:
        for i in printable[0:10:2]:
            val = val.replace(i, '*')
        if '**' not in val:
            cnt+= 1
print(cnt)'''

'''for val in set(permutations('РОСОМАХА', r = 8)):
    val = ''.join(val)
    for i in 'ОА':
        val = val.replace(i, '*')
    for i in 'РСМХ':
        val = val.replace(i, '!')
    if '!!' not in val and '**' not in val:
        cnt+= 1
print(cnt)'''

'''for val in set(permutations('АМФИБРАХИЙ', r = 10)):
    val = ''.join(val)
    if val[5] == "Б" and val[6] == 'Р' :
        cnt+= 1
print(cnt)'''

'''for val in set(permutations('ХОЧУ СОТКУ')):
    val = ''.join(val)
    if val[0] != 'У' and ' У' not in val and val[0] != ' ' and val[-1]!=' ':
        print(val)
        cnt+= 1
print(cnt-1)'''

'''for val in set(permutations('ХОЧУ В ВУЗ')):
    val = ''.join(val)
    if val[0] != 'У' and ' У' not in val and val[0] != ' ' and val[-1]!=' ' and '  ' not in val:
        print(val)
        cnt+= 1
print(cnt-1)'''

'''for val in set(permutations('КИДАЛА', r = 5)):
    val = ''.join(val)
    if 'АА' not in val:
        cnt+= 1
print(cnt)'''

