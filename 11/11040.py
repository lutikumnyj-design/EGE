from math import *

for L in range(1,1000):
    N = 10+27
    i = ceil(log2(N))
    I = ceil(L*i/8)
    if I*3548 > 12*1024:
        print(L)
        break