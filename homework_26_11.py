
# from fnmatch import fnmatch
#
# for i in range(9874, 10 ** 10 + 1, 9874):
#     if fnmatch(str(i), '89*6?7?9?'):
#         print(i, i // 9874)




# from fnmatch import fnmatch
#
# for i in range(171, 10 ** 8 + 1, 171):
#     if fnmatch(str(i), '1*23??56'):
#         print(i, i // 171)




#def divs(x):
#    i = 1
#    dividers = []
#    while i ** 2 < x:
#        if x % i == 0:
#            dividers.append(i)
#            dividers.append(x // i)
#        i += 1
#    if i ** 2 == x:
#        dividers.append(i)
#    return sorted(dividers)

#def simple(x):
#    if x <= 1:
#        return False
#    for i in range(2, x):
#        if x % i == 0:
#            return False
#    return True

# k = 0
#for i in range(1_474_999, -1 -1):
#    simple_dividers = [x for x in divs(i) if simple(x) and x != i]
#    if len(simple_dividers) != 0:
#        s = sum(simple_dividers)
#        if (s <= 42000) and (s % 6 == 0):
#            print(i, s)
            # k += 1
            # if k == 5:
            #     break





#395


#def divs(x):
#    i = 1
#    dividers = []
#    while i ** 2 < x:
#        if x % i == 0:
#            dividers.append(i)
#            dividers.append(x // i)
#        i += 1
#    if i ** 2 == x:
#        dividers.append(i)
#    return sorted(dividers)


#from fnmatch import fnmatch

#for i in range(1861, 10 ** 10 + 1, 1861):
#    if fnmatch(str(i), '3?67*2?1'):
#        M = divs(i)
#        summ = M[1] + M[-2]
#        if str(summ)[-2:] == "52":
#            print(i, M[-2])

#3167405251 1701991
#3867141251 4244941
#3967635251 2131991


#394

#def divs(x):
#    i = 1
#    dividers = []
#    while i ** 2 < x:
#        if x % i == 0:
#            dividers.append(i)
#            dividers.append(x // i)
#        i += 1
#    if i ** 2 == x:
#        dividers.append(i)
#    return sorted(dividers)


#from fnmatch import fnmatch

#for i in range(1945, 10 ** 10 + 1, 1945):
#    if fnmatch(str(i), '6?38*9?5'):
#        M = divs(i)
#        summ = M[1] + M[-2]
#        if str(summ)[-3:] == "792":
#            Summ_summ = sum([int(x) for x in str(summ)])
#            print(i, Summ_summ)

#613808935 37
#683828935 46
#6238748935 52
#6538278935 45
#6938948935 61




#390


#def divs(x):
#    i = 1
#    dividers = []
#    while i ** 2 < x:
#        if x % i == 0:
#            dividers.append(i)
#            dividers.append(x // i)
#        i += 1
#    if i ** 2 == x:
#        dividers.append(i)
#    return sorted(dividers)

#def simple(x):
#    if x <= 1:
#        return False
#    for i in range(2, x):
#        if x % i == 0:
#            return False
#    return True


#for i in range(7611999, 1, -1):
#    summ = sum([x for x in divs(i)[:-1] if simple(x)])
#    if (summ > 3500000):
#        if str(summ)[-3] == '863':
#            print(i, summ)

#7539722 3769863
#7545722 3772863
#7593722 3796863
#7599722 3799863
#7605722 3802863


