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
