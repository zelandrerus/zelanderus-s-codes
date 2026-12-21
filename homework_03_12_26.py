#114-, 125-, 186+, 190+, 223+, 256+, 257+, 297+, 299+, 316+, 331+, 374+


# 114
#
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
# max_difference = float('-inf')
# mul_1 = 0
# mul_2 = 0
# for i in range(326359, 421987):
#     if len(divs(i)) == 2:
#         divids = [x for x in divs(i)]
#         if ((divids[-1] * divids[0]) == i) and (max_difference < (divids[-1] - divids[0])):
#             max_difference = divids[-1] - divids[0]
#             mul_1, mul_2 = divids[-1], divids[0]
# print(mul_2, mul_1)


# 186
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
#
# P = 1
# k = 0
# for i in range(500_000_001, 500_020_000):
#     dels = [x for x in divs(i)[1:-1]]
#     if len(dels) >= 5:
#         P = dels[0] * dels[1] * dels[2] * dels[3] * dels[4]
#         if (P % 100 == 91) and P <= i:
#             print(P, max(dels[0], dels[1], dels[2], dels[3], dels[4]))
#             k += 1
#             if k == 5:
#                 break

# 56401891 139
# 74342691 1259
# 149721291 531
# 375291 37
# 267817291 203


# 190
# from math import isqrt
#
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
#
# k = 0
# for i in range(10_000_001, 10_200_000):
#     dels = [x for x in divs(i)[0:-1]]
#     if len(dels) >= 3:
#         S = dels[-1] + dels[-2] + dels[-3]
#         if isqrt(S) ** 2 == S:
#             print(i, S)
#             k += 1
#             if k == 5:
#                 break


# 10009199 14641
# 10012335 6007401
# 10012912 8940100
# 10019645 2582449
# 10019687 6889


# 223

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
#
# k = 0
# for i in range(1, 110_000):
#     N = 75_000_000 + i
#     dels = [x for x in divs(N) if x % 2 == 0]
#     if len(dels) % 2 != 0:
#         print(i, len(dels))
#         k += 1
#         if k == 5:
#             break

# 6752 15
# 1250 35
# 55752 27
# 80258 9
# 104768 27


# 256
# from fnmatch import fnmatchcase
#
# pattern = '12[02468]4[13579]6?8'
#
# for i in range(92, 10 ** 8, 92):
#     if fnmatchcase(str(i), pattern):
#         print(i, i // 92)
# 12043628 130909
# 12049608 130974
# 12445668 135279
# 12641628 137409
# 12647608 137474

# 257
# from fnmatch import fnmatchcase
#
# pattern = '123*[13579][02468]56'
#
# for i in range(206, 10 ** 8, 206):
#     if fnmatchcase(str(i), pattern):
#         print(i, i // 206)

# 1231056 5976
# 12313856 59776
# 12355056 59976
# 12375656 60076


# 297
# from fnmatch import fnmatch
#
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
#
# pattern = '2*5*'
#
# for i in range(3131, 10 ** 6 + 1, 3131):
#     dels = [x for x in divs(i) if fnmatch(str(x), pattern)]
#     if len(dels) == 3:
#         print(i, max(dels))

# 475912 237956
# 576104 288052
# 626200 25048
# 760833 253611
# 779619 259873
# 801536 25856
# 951824 237956


# 299
#
# from fnmatch import fnmatch
#
# pattern = f"78?56*321"
# for i in range(279, 10 ** 11 + 1, 279):
#     if fnmatch(str(i), pattern):
#         if all(j in '13579' for j in str(i)[5:-3]):
#             print(i, i // 279)
# 788565321 2826399
# 7855635321 28156399
# 7865679321 28192399
# 78156939321 280132399
# 78856113321 282638399
# 78956553321 282998399


# 316
# from fnmatch import fnmatch
#
# pattern = "24*68?35"
# for i in range(13, 10 ** 9 + 1, 13):
#     if fnmatch(str(i), pattern):
#         if str(i)[5] in '39':
#             if all(j in '02468' for j in str(i)[2:-5]):
#                 print(i, i // 13)


# 2468635 189895
# 24268335 1866795
# 24868935 1912995


# 331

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
#
# k = 0
# for i in range(900_001, 910_000):
#     dels = [x for x in divs(i)[0:-1]]
#     M = max(dels) + min(dels)
#     if M % 1000 == 112:
#         print(i, M)
#         k += 1
#         if k == 5:
#             break


# 900222 450112
# 900333 300112
# 902219 31112
# 902222 451112
# 902441 29112


# 374
def divs(x):
    dividors = []
    i = 2
    while i ** 2 <= x:
        if x % i == 0:
            if '5' in str(i):
                dividors.append(i)
                x //= i
        else:
            i += 1
    if x > 1:
        dividors.append(x)
    if len(dividors) == 5 and '5' in str(dividors[-1]):
        return sorted(dividors)


k = 0
for i in range(13_475_125, 13_478_000):
    dels = [x for x in divs(i)]
    print(i, max(dels))
    k += 1
    if k == 5:
        break
