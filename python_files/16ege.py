# from functools import lru_cache
#
# @lru_cache
# def f(n):
#     if n < 3:
#         return 2
#     if n > 2 and n % 2 == 0:
#         return 2 * f(n-2) - f(n-1) + 2
#     return 2 * f(n - 1) + f(n - 2 ) - 2
#
# print(f(170))

#
# from sys import setrecursionlimit
# setrecursionlimit(25000)
#
# def f(n):
#     if n >= 10000:
#         return 1
#     if n % 2 == 0:
#         return f(n+3) + 7
#     return f(n+1) - 3
#
# print(f(50) - f(57))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
#
# def f(n):
#     if n < 5:
#         return n
#     return 2 * n * f(n - 4)
#
#
# print((f(13766) - 9 * f(13762)) / f(13758))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(n):
#     return 2 * (g(n-3) + 8)
#
# def g(n):
#     if n < 10:
#         return 2 * n
#     return g(n-2) + 1
#
# print(f(15548))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(n):
#     return 3 * (g(n-2) + 5)
#
# def g(n):
#     if n < 8:
#         return 3 * n
#     return g(n-3) + 2
#
# print(f(12345))


# from sys import setrecursionlimit
#
# setrecursionlimit(45000)
#
# def f(n):
#     if n >= 128:
#         return f(n-5) + 1092
#     return 5 * g(n - 7) + 29
#
# def g(n):
#     if n > 303728:
#         return n - 15
#     return g(n + 8)/2 - 109
#
#
# print(f(2049))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
# def f(n):
#     if n > 30:
#         return f(n-6) + 2048
#     return 3 * (g(n-5) + 13)
#
# def g(n):
#     if n >= 221337:
#         return 2 * n + 50
#     return g(n + 11) - 48
#
# print(f(5078))



# from functools import lru_cache
#
# @lru_cache(None)
# def f(n):
#     if n <= 5:
#         return n
#     return 2 * n - 8 + f(n-2) + f(n-1) // 8
#
# print(f(163))


# from sys import setrecursionlimit
#
# setrecursionlimit(25000)
#
# def f(n):
#     if n < 10:
#         return n
#     return 3 * n + g(n-2)
#
# def g(n):
#     if n < 10:
#         return n
#     return n - 2 + f(n-1)
#
#
# print(f(2204) - g(2200))


#
# from sys import setrecursionlimit
#
# setrecursionlimit(65000)
#
# def f(n):
#     if n == 1:
#         return 1
#     return 2 * n + f(n-1)
#
# summ = sum([int(i) for i in str(f(57693))]) ** 2
# print(summ)


# from sys import setrecursionlimit
#
# setrecursionlimit(2500)
#
# def f(n):
#     if n > 3000:
#         return n
#     return (2 * n + 4) * f(n+2)
#
# print(sum([int(i) for i in str(f(20 // f(28))]))


# from functools import lru_cache
#
# @lru_cache(None)
#
# def f(n):
#     if n < 3:
#         return 1
#     if sum([int(i) for i in str(n)]) % 2 == 0:
#         return f(n-1) - f(n-2)
#     return f(n-1) + f(n//2)
#
# print(f(100))


# from functools import lru_cache
#
# @lru_cache(None)
# def f(n):
#     if n < 3:
#         return 1
#     if n % 2 == 0:
#         return g(n) + f(n-1)
#     return f(n-2) - 2 * g(n+1)
#
# @lru_cache(None)
# def g(n):
#     if n < 3:
#         return 1
#     if n % 2 == 0:
#         return f(n-3) + f(n-2)
#     return f(n+1) - g(n-1)
#
# print(g(120))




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


272

from sys import setrecursionlimit

setrecursionlimit(25000)

def f(n):
    return 3*g(n-3)+7

def g(n):
    if n <= 20:
        return n + 2
    if n > 20:
        return g(n-3) + 1

print(f(37811))
# новый : 37861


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

