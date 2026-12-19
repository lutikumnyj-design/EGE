
from itertools import *

'''graph = 'АБ БВ БЕ ЕД ДГ ДЖ ГЖ ВЖ БЖ ЕЖ'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

for i in permutations('АБВГДЕЖ'):
    if all(str(i.index(x)+1) in matrix[i.index(y)] for x,y in graph):
        print(*i)'''

graph = 'AB BH HF FD DC CE EA GC GE GF AH'.split()
matrix = '567 348 278 27 168 15 134 235'.split()

for i in permutations('ABCDEFGH'):
    if all(str(i.index(x)+1) in matrix[i.index(y)] for x,y in graph):
        print(*i)

#15+11