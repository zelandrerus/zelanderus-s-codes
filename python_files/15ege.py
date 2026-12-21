# def f(x, a):
#     return ((x % 21 == 0) <= ((x % a != 0) <= (x % 77 != 0)))
#
# for a in range(1, 1000):
#     if all(f(x, a) == 1 for x in range(1, 1000)):
#         print(a)
#



# from itertools import product
#
# def f(x, y, a):
#     return ((2 * x + y != 110) or (x < y) or (a < x))
#
# for a in range(0, 2000):
#     if all(f(x, y, a) == 1 for x, y, in product(range(0, 2000), repeat=2)):
#         print(a)


# def f(x, a):
#     return (((x & 117 != 0) and (x & 91 == 0)) <= (x & a != 0))
#
# for a in range(0, 2000):
#     if all(f(x, a) == 1 for x in range(0, 2000)):
#         print(a)


# def f(x, a):
#     return ((x % a == 0) or ((70 <= x <= 90) <= (x % 22 != 0)))
#
# for a in range(1, 20000):
#     if all(f(x, a) == 1 for x in range(0, 20000)):
#         print(a)


#
# def f(x, a):
#     return (((str(x)[0] != '2') and (str(x)[0] == '4')) <= (x > a - 20))
#
# for a in range(1, 1000):
#     if all(f(x, a) == 1 for x in range(1, 1000)):
#         print(a)


# def f(x, a):
#     return (a + 2 * x > 400 - a) and (a % 100 + 120 % a > 140)
#
# for a in range(1, 10000):
#     if all(f(x, a) for x in range(1, 10000)):
#         print(a)


# from itertools import product
#
# def f(x, y, a):
#     return (not((x < 7) or (y >= 5 * x + a - 60) or (x >= 36) or (y < 225)))
#
# for a in range(0, 1000):
#     if all(f(x, y, a) == 0 for x, y, in product(range(0, 1000), repeat=2)):
#         print(a)






#Другой тип номера


# B = list(range(54, 121))
# C = list(range(78, 152))
#
# A = []
#
# for a in range(-1000, 1000):
#     if ((a in C) <= (((a in B) and (a not in A)) <= (a not in C))) == 0:
#         A.append(a)
# print(A[-1] - A[0])




# D = list(range(7, 69))
# C = list(range(29, 101))
#
# A = []
#
# for a in range(-1000, 1000):
#     if ((a in D) <= (((a not in C) and (a not in A)) <= (a not in D))) == 0:
#         A.append(a)
#
# print(A[-1] - A[0])



# P = list(range(5, 281))
# Q = list(range(296, 400))
# R = list(range(375, 451))
#
# A = []
#
# for a in range(-1000, 1000):
#     if (((a in Q) <= (a in P)) or ((a not in A) <= (a in R))) == 0:
#         A.append(a)
#
# print(A[-1] - A[0])




# P = list(range(25, 241))
# Q = list(range(175, 301))
# R = list(range(270, 340))
#
# A = []
#
# for a in range(-1000, 1000):
#     if (((a in Q) <= (a in P)) or ((a not in A) <= (a in R))) == 0:
#         A.append(a)
#
# print(A[-1] - A[0])



# P = list(range(117, 159))
# Q = list(range(129, 180))
#
# A = []
#
# for x in range(-1000, 1000):
#     if ((x in P) <= (((x in Q) and (x not in A)) <= (x not in P))) == 0:
#         A.append(x)
#
# print(A[-1] - A[0])



# P = list(range(69, 92))
# Q = list(range(77, 115))
#
# A = []
#
# for x in range(-1000, 1000):
#     if ((x in Q) <= (((x in P) == (x in Q)) or ((x not in P) <= (x in A)))) == 0:
#         A.append(x)
#
# print(A[-1] - A[0])



#
# P = list(range(1, 41))
# Q = list(range(25, 121))
#
# A = []
#
# for x in range(-1000, 1000):
#     if ((x in Q) <= (((x not in P) and (x in Q)) <= (x in A))) == 0:
#         A.append(x)
#
# print(A[-1] - A[0])



