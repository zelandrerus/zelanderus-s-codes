# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (((x or w) <= y) or (w == z) or y) == 0:
#         print(w, z, x, y)

# from itertools import product
#
# words = map(''.join, product('АЕИКЛЧ', repeat=6))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 == 0 and word[0] not in 'ЧЛ':
#         if word.count('И') == 1 and word.count("Л") == 2:
#             print(ind, word)


# counter = 0
# for stroka in open('C:/Users/Артем/OneDrive/Desktop/asdd.txt'):
#     m = [int(num) for num in stroka.split()]
#     repeated = [x for x in m if m.count(x) == 2]
#     not_repeated = [x for x in m if m.count(x) == 1]
#     if len(repeated) == 4 and len(not_repeated) == 3:
#         avg = (max(not_repeated) + min(not_repeated)) / 2
#         if avg < max(repeated):
#             counter += 1
#
# print(counter)
#
#


# def f(n):
#     divs = []
#     d = 2
#     while d * d <= n:
#         while n % d == 0:
#             divs.append(d)
#             n //= d
#         d += 1
#
#     if n > 1:
#         divs.append(n)
#     return sorted(divs)
#
# def simple(x):
#     if x <= 1:
#         return False
#     for i in range(2, int(x ** 0.5) + 1 ):
#         if x % i == 0:
#             return False
#     return True
#
#
# k = 0
# for i in range(11_780_293_335, 11_780_300_000):
#     dels = [x for x in f(i) if x != i]
#     if len(dels) > 1:
#         M = max(dels) + min(dels)
#         if M > 85000 and str(M).count('67') == 1 and simple(M):
#             print(i, M)
#             k += 1
#             if k == 5:
#                 break





#
# min_R = float('inf')
# for n in range(0, 10000):
#     r = bin(n)[2:]
#     if sum([int(i) for i in str(r)]) % 2 == 0:
#         r = "11" + r[2:] + "0"
#     else:
#         r = '10' + r[2:] + '1'
#     R = int(r, 2)
#
#     if R > 231 and R <= min_R:
#         min_R = R
#     print(n, min_R)


# from turtle import *
#
# speed(100)
# k = 8
# screensize(5000, 5000)
# tracer(0)
#
# down()
# for i in range(8):
#     forward(16 * k)
#     right(90)
#     forward(21 * k)
#     right(90)
#
# up()
#
# forward(8 * k)
# right(90)
# forward(8 * k)
# left(90)
#
# down()
#
# for i in range(8):
#     forward(53 * k)
#     right(90)
#     forward(71 * k)
#     right(90)
# up()
# for x in range(-5 * k, 100 * k, k):
#     for y in range(-100 * k, 10 * k, k):
#         goto(x, y)
#         dot(4, 'red')
# down()
# done()


#
# from itertools import product
#
# words = map(''.join, product('АЕИКЛЧ', repeat=6))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 == 0 and "Ч" != word[0] and "Л" != word[0]:
#         if word.count("И") == 1 and word.count("Л") == 2:
#             print(ind, word)


#
# def unique_prime_factors(n):
#     factors = []
#     d = 2
#     while d ** 2 <= n:
#         if n % d == 0:
#             factors.append(d)
#             while n % d == 0:
#                 n //= d
#         d += 1
#     if n > 1:
#         factors.append(n)
#     return sorted(factors)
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
# for i in range(11_780_293_334, 11_780_300_000):
#     simple_divs = [x for x in unique_prime_factors(i) if x != i]
#     if len(simple_divs) != 0:
#         M = simple_divs[0] + simple_divs[-1]
#         if (M > 85000) and simple(M) and str(M).count('67') == 1:
#             print(i, M)
#             k += 1
#             if k == 5:
#                 break



#
# def moves(a, b):
#     return [(a - 4, b), (a, b - 4), (a // 3, b), (a, b // 3)]
#
# def win1(a, b):
#     return any(x + y <= 35 for x, y in moves(a, b))
#
# for s in range(24, 100):
#     if any(x + y > 35 and win1(x, y) for x, y in moves(13, s)):
#         print(s)
#         break


# def moves(a, b):
#     return [(a - 4, b), (a, b - 4), (a // 3, b), (a, b // 3)]
#
#
# def win1(a, b):
#     return a + b > 35 and any(x + y <= 35 for x, y in moves(a, b))
#
# def lose1(a, b):
#     return a + b > 35 and all(win1(x, y) for x, y in moves(a, b))
#
# def win2(a, b):
#     return a + b > 35 and not win1(a, b) and any(lose1(x, y) for x, y in moves(a, b))
#
# ans = [s for s in range(24, 300) if win2(13, s)]
# print(min(ans), max(ans))

# with open('C:/Users/Артем/PycharmProjects/pythonProject/17_33410.txt') as f:
#     nums = [int(num) for num in f]
#
# def check(x):
#     return str(x)[-1] == '4' and len(str(abs(x))) == 4
#
# max_el = max(x for x in nums if check(x))
# k = 0
# max_sum = float('-inf')
#
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if check(a) + check(b) + check(c) == 1 and a + b + c > max_el:
#         k += 1
#         if a + b + c > max_sum:
#             max_sum = a + b + c
# print(k, max_sum)

#
# def f(curr, end):
#     if curr > end:
#         return 0
#     if curr == end:
#         return 1
#
#     res = f(curr + 1, end)
#     if '1' in str(curr):
#         res += f(int(str(curr).replace('1', '3')), end)
#
#     return res
#
#
# print(f(13, 35) * f(35, 72))
