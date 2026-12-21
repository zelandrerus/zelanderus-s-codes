#
#
# min_R = float('inf')
# for n in range(17, 1000):
#     r = bin(n)[2:]
#     if n % 2 == 0:
#         r = "10" + r
#     else:
#         r = "1" + r + "01"
#     R = int(r, 2)
#     if R < min_R:
#         min_R = R
#
# print(min_R)





# min_R = float('inf')
# for n in range(1, 1000):
#     r = bin(n)[2:]
#     if r.count('1') % 2 == 0:
#         r = "10" + r[2:] + "0"
#     else:
#         r = "11" + r[2:] + "1"
#     R = int(r, 2)
#     if R >= 16:
#         print(n)



# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x = x // 3
#     return s
#
# for n in range(1, 1000):
#     r = f(n)
#     if n % 3 == 0:
#         r = "1" + r + "02"
#     else:
#         r = r + str(f((n % 3) * 5))
#     R = int(r, 3)
#
#     if R >= 177:
#         print(n)
#
#




# def f(x):
#     if x == 0:
#         return "0"
#     s = ""
#     while x > 0:
#         s = str(x % 3) + s
#         x = x // 3
#     return s
#
#
# min_R = float('inf')
# for n in range(1, 1000):
#     r = f(n)
#     if n % 3 == 0:
#         r = r + str(r[-2] + r[-1])
#     else:
#         sum_r = sum([int(i) for i in r])
#         r = r + f(sum_r * 2)
#     R = int(r, 3)
#     if R < min_R and R > 520 and R % 2 != 0:
#         min_R = R
#
# print(min_R)
#
# min_R = float('inf')
# for n in range(19, 1000):
#     r = bin(n)[2:]
#     if n % 2 == 0:
#         r = "10" + r
#     else:
#         r = '1' + r + '01'
#
#     R = int(r, 2)
#
#     if R < min_R:
#         min_R = R
#
# print(min_R)



#428

# for n in range(1, 1000):
#     r = bin(n)[2:]
#     if n % 3 == 0:
#         r = r + r[-3:]
#     else:
#         leftover = bin((n % 3) * 3)[2:]
#         r = r + leftover
#     R = int(r, 2)
#
#     if 125 < R < 140:
#         print(n, R)


#437

# for n in range(1, 1000):
#     r = bin(n)[2:]
#     if sum([int(x) for x in r]) % 2 == 0:
#         r = "10" + r[2:] + "0"
#     else:
#         r = "11" + r[2:] + "1"
#     R = int(r, 2)
#
#     if R >= 16:
#         print(n, R)



#420

# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x = x // 3
#     return s
#
# for n in range(1, 1000):
#     r = f(n)
#     if n % 3 == 0:
#         r = "1" + r + r[-2:]
#     else:
#         addition = f(sum([int(x) for x in r]) * 5)
#         r = r + addition
#     R = int(r, 3)
#     if 990 < R < 1010:
#         print(R)


#391

# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 4) + s
#         x = x // 4
#     return s
#
# min_R = float("inf")
# for n in range(0, 100000):
#     r = f(n)
#     if n % 2 == 0:
#         r = "12" + r + f(3 * int(r[-1]))
#     else:
#         r = "13" + r + '21'
#     R = int(r, 4)
#
#     if R < min_R and R > 50:
#         min_R = R
#
# print(min_R)
#96


#410
#
#
# max_R = float("-inf")
# for n in range(0, 1000):
#     r = oct(n)[2:]
#     if r[0] == '5':
#         r = r.replace('2', "a")
#         r = r.replace('1', '2')
#         r = r.replace("a", '1')
#         r = '11' + r
#     else:
#         r = r + '10'
#         r  = "2" + r[1:-1] + "0"
#     R = int(r, 8)
#     if R >= max_R and R < 1354:
#         max_R = R
#         print(n, max_R)

#408
# max_R = float("-inf")
#
# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 5) + s
#         x = x // 5
#     return s
#
# for n in range(0, 10000):
#     r = f(n)
#     if r[-1] == '0':
#         r = r.replace("1", "a") #4
#         r = r.replace("4", "1")
#         r = r.replace("a", '4')
#         r = '33' + r
#     else:
#         r = r + "44"
#         r = '3' + r[1:-1] + '2'
#
#     R = int(r, 5)
#
#     if R >= max_R and R < 1922:
#         max_R = R
#         print(n, max_R)

#407

#
# def f(x):
#     if x == 0:
#         return '0'
#     s = ''
#     while x > 0:
#         s = str(x % 7) + s
#         x = x // 7
#     return s
#
#
# max_R = float('-inf')
# for n in range(0, 10000):
#     r = f(n)
#     if r[-1] == '2':
#         r = r.replace("3", 'a') #1
#         r = r.replace('1', '3')
#         r = r.replace('a', '1')
#         r = '21' + r
#     else:
#         r ='31' + r
#         r = '1' + r[1:-1] + '6'
#
#     R = int(r, 7)
#
#     if R >= max_R and R < 744:
#         max_R = R
#         print(n, max_R)


#403
#
# def f(x):
#     if x == 0:
#         return "0"
#
#     s = ''
#     while x > 0:
#         s = str(x % 5) + s
#         x = x // 5
#     return s
#
# min_R = float('inf')
# for n in range(0, 100000):
#     r = f(n)
#
#     if sum([int(x) for x in r]) % 5 == 0:
#         r = r.replace('0', 'a') #1
#         r = r.replace('1', '0')
#         r = r.replace('a', '1')
#         r = r + '14'
#     else:
#         r = r + '33'
#         r = '44' + r[2:]
#
#
#     R = int(r, 5)
#
#     if R <= min_R and R > 370:
#         min_R = R
#         print(n, min_R)


#402


# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 4) + s
#         x = x // 4
#
#     return s
#
# min_R = float('inf')
# for n in range(0, 10000):
#     r = f(n)
#
#     if sum([int(x) for x in r]) % 4 == 0:
#         r = r.replace("0", "a") # 3
#         r = r.replace('3', '0')
#         r = r.replace('a', '3')
#         r = r + '21'
#     else:
#         r = r + "22"
#         r = '11' + r[2:]
#
#     R = int(r, 4)
#
#     if R <= min_R and R > 200:
#         min_R = R
#         print(n, min_R)





#397

# for n in range(0, 10000):
#     r = bin(n)[2:]
#
#     if r.count("1") % 2 == 0:
#         r =  r + "0"
#         r = '10' + r[2:]
#     else:
#         r = r + '1'
#         r =  '11' + r[2:]
#
#
#     R = int(r, 2)
#
#     if R > 480 and R < 550:
#
#         print(n, R)
# 176

#398
# for n in range(0, 10000):
#     r = bin(n)[2:]
#
#     r = r + str(r.count('1') % 2)
#     r = r + str(r.count('1') % 2)
#
#
#     R = int(r, 2)
#
#     if R > 253 and R < 270:
#
#         print(n, R)
#64

# 399
# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x = x // 3
#
#     return s
#
# for n in range(0, 10000):
#     r = f(n)
#
#     if n % 3 == 0:
#         r =  r + r[-2:]
#     else:
#         r = r + f((n % 3) * 3)
#
#
#     R = int(r, 3)
#
#     if R <= 160 and R > 140:
#
#         print(n, R)

#16

#400


# for n in range(0, 10000):
#     r = bin(n)[2:]
#
#     r = r + str(r.count('1') % 2)
#     r = r + str(r.count('1') % 2)
#
#
#     R = int(r, 2)
#
#     if R > 85 and R < 100:
#
#         print(n, R)

#21

#401

# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x = x // 3
#
#     return s
#
# min_R = float('inf')
# for n in range(0, 10000):
#     r = f(n)
#     if sum([int(x) for x in r]) % 3 == 0:
#         r = r.replace('0', 'a') #1
#         r = r.replace('1', '0')
#         r = r.replace('a', '1')
#         r = '10' + r
#     else:
#         r = r + '101'
#         r = '22' + r[2:]
#     R = int(r, 3)
#
#     if R > 314 and R <= min_R:
#         min_R = R
#         print(n, min_R)
# #72

# 402

# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 4) + s
#         x = x // 4
#
#     return s
#
# min_R = float("inf")
# for n in range(0, 10000):
#     r = f(n)
#
#     if sum(int(x) for x in r) % 4 == 0:
#         r = r.replace("0", "a") # 3
#         r = r.replace("3", '0')
#         r = r.replace('a', '3')
#         r = r + '21'
#     else:
#         r = r +'22'
#         r = '11' + r[2:]
#
#
#     R = int(r, 4)
#
#     if R > 200 and R <= min_R:
#         min_R = R
#
#         print(n, min_R)

#49

#403
# def f(x):
#     if x == 0:
#         return "0"
#     s = ''
#     while x > 0:
#         s = str(x % 5) + s
#         x = x // 5
#     return s
#
# min_R = float('inf')
# for n in range(0, 100000):
#     r = f(n)
#
#     if sum([int(x) for x in r]) % 5 == 0:
#         r = r.replace('0', 'a') #1
#         r = r.replace('1', '0')
#         r = r.replace('a', '1')
#         r = r + '14'
#     else:
#         r = r + '33'
#         r = '44' + r[2:]
#
#
#     R = int(r, 5)
#
#     if R <= min_R and R > 370:
#         min_R = R
#         print(n, min_R)
#
# #41
#


