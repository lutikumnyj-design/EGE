from math import *

L = 252
N = 1710
n = 4096
i = ceil(log2(N))
I = ceil(L*i / 8)
V = n * I / 1024
print(V)