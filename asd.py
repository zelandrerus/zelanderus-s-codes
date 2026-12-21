def simple(x):
   if x <= 1:
       return False
   for i in range(2, x):
       if x % i == 0:
           return False
   return True


def divs(x):
    i = 1
    dividers = []
    while i ** 2 < x:
        if x % i == 0:
            if simple(i):
                dividers.append(i)
                dividers.append(x // i)
        i += 1
    if i ** 2 == x:
        if simple(i):
            dividers.append(i)
    return sorted(dividers)



k = 0
for i in range(8_700_001, 10_000_000):
    divids = [x for x in divs(i) if (x != i) and simple(x)]
    for i in range(len(divids) - 1):
        a, b = divids[i], divids[i + 1]
        if a ** 2 * b ** 2 == i:
            print(i, a + b)
            k += 1
            if k == 5:
                break
