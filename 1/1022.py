
from itertools import *

'''graph = 'АБ БВ БЕ ЕД ДГ ДЖ ГЖ ВЖ БЖ ЕЖ'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

for i in permutations('АБВГДЕЖ'):
    if all(str(i.index(x)+1) in matrix[i.index(y)] for x,y in graph):
        print(*i)'''

graph = 'CH HA AD DF BF CB HE BE AE GD GF'.split()
matrix = '567 38 248 367 168 145 14 235'.split()

for i in permutations('ABCDEFGH'):
    if all(str(i.index(x)+1) in matrix[i.index(y)] for x,y in graph):
        print(*i)

#5+8