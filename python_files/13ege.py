# def f(start, end):
#     if start < end or start == 36:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 3, end)
#     b = f(start - 6, end)
#     c = f(start // 2, end)
#     return a + b + c
#
# print(f(86, 53) * f(53, 12))


# def f(start, end):
#     if start == end:
#         return 1
#     if start > end or start > 150:
#         return 0
#     a = f(start * 2, end)
#     b = f(start * 4, end)
#     c = f(start + 1, end)
#     return a + b + c
#
# print(f(36, 156))


# def f(start, end):
#     if start < end or start == 8:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 1, end)
#     b = f(start - 4, end)
#     c = f(start // 3, end)
#     return a + b + c
#
# print(f(19, 14) * f(14, 2))


# def f(start, end):
#     if start > end or start == 10:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 1, end)
#     b = f(start + 2, end)
#     c = f(start * 2, end)
#     return a + b + c
#
# print(f(3, 7) * f(7, 20))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(start, end):
#     if start > end or 9 < start < 100:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 1, end)
#     b = f(start * 15, end)
#     return a + b
#
# print(f(5, 2000))


# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 1, end)
#     b = f(start ** 2, end)
#     c = f(start + 4, end)
#     if start % 3 == 0:
#         return a + b + c
#     return b + c
#
# print(f(3, 50))


# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 1, end)
#     b = f(start + 2, end)
#     if start % 10 == 8 and start % 10 == 9:
#         return a
#     return a + b
#
# print(f(1, 30))


# from sys import setrecursionlimit
#
# setrecursionlimit(10000000)
# def f(start, end):
#     if start < end:
#         return 0
#     if start == end:
#         return 1
#     if start < 17:
#         return f(start - 3, end)
#     return f(start -3, end) + f(start % 17, end)
#
# print(f(1200, 3))


# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 3, end)
#     b = f(start * 3, end)
#     c = f(start * 5, end)
#     return a + b + c
#
# print(f(4, 117))


# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 2, end)
#     b = f(start + 4, end)
#     c = f(start * 2, end)
#     return a + b + c
#
# print(f(6, 24))


# def f(start, end, k):
#     if start < end:
#         return 0
#     if start == end and k == 5:
#         return 1
#     a = f(start - 3, end, k + 1)
#     b = f(start // 2, end, k + 1)
#     c = f(start // 5, end, k + 1)
#     return a + b + c
#
# print(f(161, 14, 0))


# def f(start, end, k):
#     if start > end or start == 9:
#         return 0
#     if start == end and k == 6:
#         return 1
#     a = f(start + 1, end, k + 1)
#     b = f(start + 3, end, k + 1)
#     c = f(start * 10 + 2, end, k + 1)
#     d = f(start * 2 , end, k + 1)
#     return a + b + c + d
#
# print(f(3, 43, 0))

# def f(start, end, k):
#     if start < end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 1, end, k="1")
#     b = f(start - 5, end, k="2" )
#     c = f(start // 3, end, k="3")
#     if k == "1":
#         return b + c
#     if k == "2":
#         return a + c
#     if k == "3":
#         return a + b
#     return a + b + c
#
# print(f(50, 10, ""))



# def f(start, end, k):
#     if start < end:
#         return 0
#     if start == end:
#         return 1
#     a = f(start -1, end, k="1")
#     b = f(start % 2, end, k='2')
#     c = f(start % 3, end, k='3')
#     if k == "2":
#         return a + c
#     if k == "3":
#         return b + a
#     return a + b + c
#
# print(f(100, 5, ""))







# 366

# def f(start, end):
#     if start > end:
#         return 0
#     if start == end:
#         return 1
#     if start % 10 == 0 or start % 10 == 1:
#         return f(start + 1, end)
#     return f(start + 1, end) + f(start * (start % 10), end)
#
# print(f(24, 150))
# мой ответ: 12

# 365
# lst = []
# def f(start, k):
#     if start in lst:
#         return 0
#     if start not in lst and k == 7:
#         lst.append(start)
#         return 1
#     a = f(start + 5, k + 1)
#     b = f(start - 3, k + 1)
#     c = f(start + 1, k + 1)
#     return a + b + c
#
# print(f(2, 0))
# мой ответ: 13


# 345
#
# def f(start, end):
#     if start < end or start == 36:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 3, end)
#     b = f(start - 6, end)
#     c = f(start // 2, end)
#     return a + b + c
#
# print(f(86, 53) * f(53, 12))
# мой ответ: 144


# 339
#
# def f(start, end):
#     if start > end or start == 9:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 1, end)
#     b = f(start * 2, end)
#     c = f(start * 3, end)
#     return a + b + c
#
# print(f(1, 14) * f(14, 26))
# мой ответ : 30


# 334
#
# def f(start, end):
#
#     if start < end or start == 28:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 2, end)
#
#     if start % 2 == 0:
#         b = f(start // 2, end)
#     else:
#         b = f(start - 3, end)
#
#     return a + b
#
# print(f(98, 1))
# мой ответ: 12318


# 333
#
# def f(start, end):
#     if start < end or start == 18:
#         return 0
#     if start == end:
#         return 1
#     a = f(start - 2, end)
#     if start % 2 == 0:
#         b = f(start / 2, end)
#     else:
#         b = f(start - 3, end)
#     return a + b
#
# print(f(55, 3))
# мой ответ : 975


# 182
# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(start, end, k):
#     if start > end or k > 2:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 2, end, k)
# #нечетное = k + 1
#     if start % 2 == 0:
#         c = f(start * 2 + 1, end, k + 1)
#         return a + c
#     else:
#         b = f(start * 2, end, k)
#         return a + b
#
#
# print(f(2, 35, 0))
# мой ответ: 14


# 183
# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
# def f(start, end, k):
#     if start > end or k == 6:
#         return 0
#     if start == end:
#         return 1
#     a = f(start + 3, end, k)
#     if start % 2 == 0:
#         c = f(start * 2 + 1, end, k)
#         return a + c
#     else:
#         b = f(start * 2, end, k + 1)
#         return a + b
#
#
# print(f(1, 76, 0))
# мой ответ: 60