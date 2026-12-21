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





