# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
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


#185, 391, 388, 383, 321, 252, 254, 328


#185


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
# k = 0
# for i in range(400_000_001, 400_010_000):
#     dels = [x for x in divs(i) if x != i and x != 1]
#     if len(dels) >= 5:
#         P = dels[0] * dels[1] * dels[2] * dels[3] * dels[4]
#         if (P % 100 == 17) and (P <= i):
#             print(P, dels[4])
#             k += 1
#             if k == 5:
#                 break
#
# 782217 37
# 166617 33
# 2880117 93
# 74874717 111
# 725517 53



#391

# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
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
# k = 0
# for i in range(4_443_999, 1, -1):
#     dels = [x for x in divs(i) if (x != i) and simple(x)]
#     S = sum(dels)
#     if (S % 123 == 0) and (S > 2_000_000):
#         print(i, S)
#         k += 1
#         if k == 5:
#             break

# 4443981 3075
# 4443965 888798
# 4443523 6273
# 4443325 2091
# 4443149 83886


#388
#
# #
# from re import fullmatch
#
# k = 0
# for i in range(2026, 10**10, 2026):
#     if fullmatch(r'3[02468]456[02468]9[0123456789]*2', str(i)):
#         print(i, i // 2026)
#         k += 1
#         if k == 5:
#             break
# #
# 3045629072 1503272
# 3045649332 1503282
# 3045669592 1503292
# 3045689852 1503302
# 3245609454 1601979


#383


# from re import fullmatch
#
# for i in range(2026, 10 ** 10 + 1, 2026):
#     if fullmatch("5[02468]43[02468]73[0123456789]*4", str(i)):
#         print(i, i // 2026)

# 5043573024 2489424
# 5143373784 2538684
# 5243073244 2587894
# 5243873514 2588289
# 5443373734 2686759
# 5543073194 2735969
# 5543873464 2736364
# 5743373684 2834834
# 5843073144 2884044
# 5843873414 2884439


#321

# from fnmatch import fnmatch
#
# for i in range(133, 10 ** 10 + 1, 133):
#     if fnmatch(str(i), '1[02468]2157*4'):
#         if all(x in '13579' for x in str(i)[5:-1]):
#             print(i, i // 133)
#
# 122157574 918478
# 1021575394 7681018
# 1421575554 10688538
# 1821575714 13696058


#252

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
# for i in range(1_000_001, 2_000_000):
#     dels = [x for x in divs(i)]
#     if len(dels) > 40:
#         if sum(dels) % 2 != 0:
#             total_mul = 1
#             for j in dels:
#                 total_mul = total_mul * j
#             if total_mul % 2 != 0:
#                 print(i, len(dels))
#                 k += 1
#                 if k == 6:
#                     break

# 1071225 45
# 1147041 45
# 1334025 81
# 1432809 45
# 1625625 45
# 1656369 45


#254


# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
#
# from fnmatch import fnmatch
#
# for i in range(9998, 10 ** 7 + 1, 9998):
#     if fnmatch(str(i), '9*?'):
#         if simple(int(str(i)[1:-1])):
#             print(i, i // 9998)

# 9028194 903
# 9808038 981
# 9918016 992
# 9928014 993



#328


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
# k = 0
# for i in range(600_001, 1_000_000):
#     simple_dels = [z for z in divs(i) if (z % 10 == 7) and (z != i) and(z != 7)]
#     if len(simple_dels) > 0:
#         print(i, min(simple_dels))
#         k += 1
#         if k == 5:
#             break

# 600001 437
# 600002 47
# 600003 1227
# 600005 217
# 600012 16667

#114 -

# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, x):
#         if x % i == 0:
#             return False
#     return True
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
# max_diff = -1
# dels_for_max_diff = []
# for i in range(326359, 421987):
#     dels = [x for x in divs(i) if simple(x)]
#     for j in dels:
#         for q in dels:
#             if (q != j) and (q * j == i):
#                 if (max(q, j) - max(q, j)) > max_diff:
#                     max_diff = max(q, j) - max(q, j)
#                     dels_for_max_diff = dels
#
#
# print(dels_for_max_diff)
# #40168 [29, 14551]

#125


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
#     for i in range(2, int(x ** 0.5) + 1):
#         if x % i == 0:
#             return False
#     return True
#
# def equal_ends(j, p, q):
#     return j % 10 == q % 10 == p % 10
#
# number = 0
# count = 0
# min_diff = float('inf')
# for i in range(485617, 529679):
#     dels = divs(i)
#     simple_dels = [x for x in dels if simple(x)]
#     if 3 == len(simple_dels):
#         if equal_ends(simple_dels[0], simple_dels[1], simple_dels[2]):
#             if simple_dels[0] * simple_dels[1] * simple_dels[2] == i:
#                 count += 1
#                 diff = max(simple_dels) - min(simple_dels)
#                 if diff < min_diff:
#                     min_diff = diff
#                     number = i
#
# print(count, number)

# 231 508049

