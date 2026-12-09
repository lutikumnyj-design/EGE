from math import *

'''i = 22
L = 2560*1440
I = ceil(L*i/8)
L2 = 1920*1080
i2 = 20
I2 = ceil(L2*i2/8)
ec = (I/1024*130)-(I2/1024*130)
print(ec)'''

for N in range(1,10000):
    i = ceil(log2(N))
    L = 2783
    n = 3845627
    I = i*L/8
    if I*n > 11*2**30:
        print(N)



