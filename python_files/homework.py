# 276
# from sys import setrecursionlimit
#
# setrecursionlimit(55000)
#
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return n * f(n-1)
#
# print((f(42038) + 3 * f(42037)) / f(42036))
# мой ответ: 1767277517


# 272
#
# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(n):
#     return 3*(g(n-3)+7)
#
# def g(n):
#     if n <= 20:
#         return n + 2
#     if n > 20:
#         return g(n-3) + 1
#
# print(f(37811))
# мой ответ: 37875


# 260
# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(n):
#     if n >= 50000:
#         return 3 * n + f(n-4)
#     return 2 * n + g(n-3)
#
# def g(n):
#     if n >= 50000:
#         return (n - 6)**2
#     return 7 + n + g(n+7)
#
# print(f(65432))
# мой ответ: 3167728160


# 195
#
# def f(n):
#     if n >= 5000:
#         return n
#     if n % 5 != 0:
#         return n * f(n+1)
#     return n * f(n+2)/5
#
# print(f(4975) /f(4978))
# мой ответ: 4952115


# 185
# f(2024) = 2024 + 1 + f(2022)
# f(2022) = 2022 + 1 + f(2020)
#
# f(2024) - f(2020) = 2024 + 1 + f(2022) - f(2020) = 2024 + 1 + 2022 + 1 + f(2020) - f(2020) = 2024 + 1 + 2022 + 1 = 4048
# мой ответ: 4048


# 19
#
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return 2 * f(n-1) + g(n-1) - 2 * n
#
# def g(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return f(n-1) + 2 * g(n-1) + n
#
# print(f(14) + g(14))
# мой ответ: 1195750


# 124
# from functools import lru_cache
#
# @lru_cache(None)
# def f(n):
#     if n < 3:
#         return 1
#     if n > 2 and n % 2 == 0:
#         return g(n) + f(n-1)
#     if n > 2 and n % 2 != 0:
#         return f(n-2) - 2 * g(n+1)
#
# @lru_cache(None)
# def g(n):
#     if n < 3:
#         return 1
#     if n > 2 and n % 2 == 0:
#         return f(n-3) + f(n-2)
#     if n > 2 and n % 2 != 0:
#         return f(n+1) - g(n-1)
#
# print(g(120))
# мой ответ: 118


# 69
#
# def f(n):
#     if n < 4:
#         return n-1
#     if n >= 4 and n % 3 == 0:
#         return n + 2*f(n-1)
#     if n >= 4 and n % 3 != 0:
#         return f(n-2) + f(n-3)
#
# print(sum(int(i) for i in str(f(25))))
# мой ответ: 13
