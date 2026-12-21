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



#
# def divs(x):
#     i = 1
#     dividers = []
#     while i ** 2 < x:
#         if x % i == 0:
#             dividers.append(i)
#             dividers.append(x // i)
#         i += 1
#     if i ** 2 == x:
#         dividers.append(i)
#     return sorted(dividers)
#
# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
#
#
# k = 0
# for i in range(1_474_999, -1, -1):
#     simple_dividers = [x for x in divs(i) if simple(x) and x != i]
#     if len(simple_dividers) != 0:
#         s = sum(simple_dividers)
#         if (s <= 42000) and (s % 6 == 0):
#             print(i, s)
#             k += 1
#             if k == 5:
#                 break
#



# def divs(x):
#     i = 1
#     dividers = []
#     while i ** 2 < x:
#         if x % i == 0:
#             dividers.append(i)
#             dividers.append(x // i)
#         i += 1
#
#     if i ** 2 == x:
#         dividers.append(i)
#     return sorted(dividers)
#
#
# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
#
# k = 0
# for i in range(5_400_000, 10_000_000):
#     simple_divs = [x for x in divs(i) if x != i and simple(x)]
#     if len(simple_divs) != 0:
#         M = simple_divs[0] + simple_divs[-1]
#         if (M > 60000) and (str(M) == str(M)[::-1]):
#             print(i, M)
#             k += 1
#             if k == 5:
#                 break

# from fnmatch import fnmatch
#
#
# for i in range(7993, 10 ** 10 + 1, 7993):
#     if fnmatch(str(i), '4*4736*1'):
#         print(i, i // 7993)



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

#
# def divs(x):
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
#
# def simple(x):
#    if x <= 1:
#        return False
#    for i in range(2, x):
#        if x % i == 0:
#            return False
#    return True
#
#
# for i in range(7611999, 1, -1):
#    summ = sum([x for x in divs(i)[:-1] if simple(x)])
#    if summ > 3500000:
#        if summ % 1000 == 863:
#            print(i, summ)

#7539722 3769863
#7545722 3772863
#7593722 3796863
#7599722 3799863
#7605722 3802863


#395, 394, 390, 353, 354, 400, 389, 321

#353
# def divs(x):
#     i = 1
#     dividers = []
#     while i ** 2 < x:
#         if x % i == 0:
#             dividers.append(i)
#             dividers.append(x // i)
#         i += 1
#     if i ** 2 == x:
#         dividers.append(i)
#     return sorted(dividers)
#
# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
#
#
#
# k = 0
# for i in range(9_500_001, 10_000_000):
#     divid = [x for x in divs(i) if simple(x) and x != i]
#
#     if len(divid) > 0:
#         F = sum(divid) // len(divid)
#         if (F != 0) and (F % 813 == 0):
#             print(i, F)
#             k += 1
#             if k == 5:
#                 break





# 9506348 3252
# 9507567 38211
# 9506956 76422
# 9504870 804057
# 9504774 1056087
#354

#
# def simple(x):
#    if x <= 1:
#        return False
#    for i in range(2, x):
#        if x % i == 0:
#            return False
#    return True
#
#
# def divs(x):
#    i = 1
#    dividers = []
#    while i ** 2 < x:
#        if (x % i == 0) and simple(i):
#            dividers.append(i)
#            dividers.append(x // i)
#        i += 1
#    if (i ** 2 == x) and simple(i):
#        dividers.append(i)
#    return sorted(dividers)
#
#
#
# n = 55_000_001
# k = 0
# while k < 4:
#     divid = divs(n)
#     for i in range(len(divid)):
#         if str(divid[i])[-3:] == '777' and n != divid[i]:
#             print(n, divid[i])
#             k += 1
#     n += 1
#
#


#400

# #
# def simple(x):
#    if x <= 1:
#        return False
#    for i in range(2, x):
#        if x % i == 0:
#            return False
#    return True
#
#
# def divs(x):
#     i = 1
#     dividers = []
#     while i ** 2 < x:
#         if x % i == 0:
#             if simple(i):
#                 dividers.append(i)
#                 dividers.append(x // i)
#         i += 1
#     if i ** 2 == x:
#         if simple(i):
#             dividers.append(i)
#     return sorted(dividers)
#
#
#
# k = 0
# for i in range(8_700_001, 10_000_000):
#     divids = [x for x in divs(i) if (x != i) and simple(x)]
#     for i in range(len(divids) - 1):
#         a, b = divids[i], divids[i + 1]
#         if a ** 2 * b ** 2 == i:
#             print(i, a + b)
#             k += 1
#             if k == 5:
#                 break


#389


# from fnmatch import fnmatch
#
# for i in range(2027, 10**10 + 1, 2027):
#     if fnmatch(str(i), '7?43?38*1'):
#         print(i, i // 2027)


#754333861 372143
#7943738001 3918963


#321
#
# from fnmatch import fnmatch
#
# for i in range(133, 10**10 + 1, 133):
#     if fnmatch(str(i), '1?2157*4'):
#         if str(i)[1] in '02468':
#             s = str(i)[5:-1]
#             flag = True
#             for j in s:
#                 if j in '02468':
#                     flag = False
#             if flag:
#                 print(i, i // 133)
#

#
# from re import fullmatch
#
#
# for i in range(133, 10**10 + 1, 133):
#     if fullmatch(r'1[02468]2157[13579]*4', str(i)):
#         print(i, i // 133)
#


# from re import fullmatch
#
# k = 0
# for i in range(10980, 10**10 + 1, 10980):
#     if fullmatch(r'20[13579]{2}22[02468]*', str(i)):
#         print(i, i // 10980)
#         k += 1
#         if k == 5:
#             break

# from fnmatch import fnmatch
#
# k = 0
# for i in range(10980, 10 ** 10, 10980):
#     if fnmatch(str(i), '20**22?'):
#         if str(i)[2] in '13579' and str(i)[3] in '13579':
#             s = str(i)[6:]
#             flag = True
#             for j in s:
#                 if j in '13579':
#                     flag = False
#         if flag:
#             print(i, i // 10980)
#             k += 1
#             if k == 5:
#                 break


# from re import fullmatch
#
# for i in range(9231, 10**10 + 1, 9231):
#     if fullmatch('[02468]*12[13579]4[13579]', str(i)):
#         print(i, i // 9231)

from fnmatch import fnmatch

