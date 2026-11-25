from string import printable

for x in printable[:22]:
    num_1 = int(f"18{x}89957", 22)
    num_2 = int(f"80{x}33", 22)
    num_3 = int(f"521{x}6", 22)
    summ = num_1 + num_2 + num_3
    if summ % 21 == 0:
        print(summ//21)