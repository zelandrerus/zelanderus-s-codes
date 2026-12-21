from audioop import avgpp

#
# str_number = 0
#
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     str_number += 1
#     m = [int(x) for x in stroka.split()]
#     all_different = [x for x in m if m.count(x) == 1]
#     if len(all_different) == 6:
#         m = sorted(m)
#         if 2 * (m[0] + m[1] + m[2]) < (m[3] + m[4] + m[5]):
#             print(str_number)
#     #str_number += 1



#
# str_number = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     repeat_3 = [x for x in m if m.count(x) == 3]
#     n_repeat = [x for x in m if m.count(x) == 1]
#     if len(repeat_3) == 3 and len(n_repeat) == 4:
#        if sum(n_repeat) / 4 > repeat_3[0]:
#            print(str_number)
#     str_number += 1









#девятые номера

#228, 254, 288, 285, 259, 235


#228
# #
# str_number = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     avg = (max(m) + min(m)) / 2
#     other_avg = (sum(m) - max(m) - min(m)) / 4
#     if len(set(m)) == 6:
#        if avg > other_avg:
#            str_number += 1
#
# print(str_number)
#1286



#254
#
# total = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     n_repeat = [x for x in m if m.count(x) == 1]
#     repeat_3 = [x for x in set(m) if m.count(x) == 3]
#     if len(repeat_3) == 2 and len(n_repeat) == 1:
#         avg_repeat = sum(repeat_3 * 3) / 6
#         if avg_repeat < n_repeat[0]:
#             total += n_repeat[0]
# print(total)
# #350230



#288
#
# total = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     if len(set(m)) == 5:
#         m = sorted(m)
#         if 2 * (m[0] + m[-1]) > sum(m[1:4]):
#             print(sum(m))
#             break
#1533



#285

#x = [1, 2, 3, 4]
#a, b, c, d = x
#print(a, b, c, d)

# str_number = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = sorted([int(x) for x in stroka.split()])
#     a, b, c, d = m
#     if d < a + b + c:
#         if not((a + b == sum(m) / 2) or (a + c == sum(m) / 2) or (a + d == sum(m) / 2)):
#             str_number += 1
# print(str_number)

#2500


#259

# str_number = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     if m[0] == max(m) and m[-1] == min(m):
#         if m[1] < m[2] < m[3] < m[4]:
#             if ((m[0] + m[-1]) / 2) in m:
#                 print(str_number, m)
#     str_number += 1
#
#
#



#235
# str_number = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     if len(set(m)) != 6:
#         if m.count(max(m)) == 1:
#             repeated = sum([x for x in m if m.count(x) > 1])
#             if repeated < max(m):
#                 str_number += 1
# print(str_number)
#882




#250
# str_amount = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     repeat_3 = [x for x in m if m.count(x) >= 3]
#     n_repeat = [x for x in m if m.count(x) == 1]
#     if len(repeat_3) >= 3 and len(n_repeat) > 0:
#         repeated = [x for x in m if m.count(x) >= 2]
#         if sum(repeated) / len(repeated) < sum(n_repeat) / len(n_repeat):
#             str_amount += 1
#
# print(str_amount)


#226
#
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     repeat_2 = [x for x in m if m.count(x) == 2]
#     n_repeat = [x for x in m if m.count(x) == 1]
#     if len(repeat_2) == 4 and len(n_repeat) == 3:
#         if m.count(max(m)) == 1:
#             print(sum(m))
#             break


#244
# str_amount = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     m = sorted(m)
#     a, b, c, d = m
#     if d < (a + b + c):
#         repeat = [x for x in m if m.count(x) == 2]
#         if len(repeat) == 2:
#             str_amount += 1
#
# print(str_amount)



#268
#
# min_sum = float("inf")
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     k = [x for x in m if x % 2 == 0]
#     z = [x for x in m if x % 2 != 0]
#     devid_3 = [x for x in m if x % 3 == 0]
#     devid_5 = [x for x in m if x % 5 == 0]
#     avg = sum(m) / len(m)
#     difference = max(m) - min(m)
#     if 1 <= (sum(k) < sum(z)) + (len(devid_3) < len(devid_5)) + (avg >= difference) < 3:
#         if sum(m) <= min_sum:
#             min_sum = sum(m)
# print(abs(min_sum))


#279
# #
# def square(x):
#     for i in range(1, x):
#         if i ** 2 == x:
#             return True
#     return False
#
# def qube(x):
#     for i in range(1, x):
#         if i ** 3 == x:
#             return True
#     return False
#
# str_number = 1
# total = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     if str_number % 2 == 0:
#         root = [x for x in m if square(x)]
#         q_root = [x for x in m if qube(x)]
#         if len(root) > 0 and len(q_root) > 0:
#             total += str_number
#     str_number += 1
#
#
# print(total)
#






# #282
# def qube(x):
#     for i in range(1, x):
#         if i ** 3 == x:
#             return True
#     return False
#
# str_number = 1
# total = 0
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = sorted([int(x) for x in stroka.split()])
#     if str_number % 2 != 0:
#         if (m[0] + m[-1]) / 2 < sum(m[1:6]) / 5:
#             if len([x for x in m if qube(x)]) > 0:
#                 total += str_number
#     str_number += 1
#
# print(total)

#274
# str_number = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = sorted([int(x) for x in stroka.split()])
#     n_repeated = [x for x in m if m.count(x) == 1 ]
#     repeated = [x for x in m if m.count (x) == 3 ]
#     if len(n_repeated) == 1 and len(set(repeated)) == 2:
#         if n_repeated[0] <= min(repeated) :
#             print (str_number, min(repeated))
#     str_number += 1
# Ответ 40

#249

# counter = 0
#
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     numbers = [int(x) for x in stroka.split()]
#     repeated = [x for x in numbers if numbers.count(x) > 1]
#     n_repeated = [x for x in numbers if numbers.count(x) == 1]
#     repeat_3t = any(numbers.count(x) >= 3 for x in numbers)
#     if repeat_3t and n_repeated:
#         avg_repeated = sum(repeated) / len(repeated)
#         avg_n_repeated = sum(n_repeated) / len(n_repeated)
#         if avg_repeated > avg_n_repeated:
#             counter += 1
#
# print(counter)
# Ответ 253


#222
# str_number = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = sorted([int(x) for x in stroka.split()])
#     n_repeated = [x for x in m if m.count (x) == 1 ]
#     repeated_2 = [x for x in m if m.count (x) == 2 ]
#     if len(n_repeated) == 4 and len(repeated_2) == 2:
#         avg = sum(n_repeated)  / len(n_repeated)
#         if repeated_2[0] >= avg:
#             print(str_number)
#     str_number += 1
#Ответ 34

#199 ====

counter = 0
for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
    m = [int(x) for x in stroka.split()]
    n_repeated = [x for x in m if m.count(x) == 1]
    repeated_2 = [x for x in m if m.count(x) == 2]
    chet = [x for x in m if x % 2 == 0]
    nchet = [x for x in m if x % 2 != 0]
    if len(chet) == 0:
        avg_chet = 0
    else:
        avg_chet = sum(chet) / len(chet)
    if len(nchet) == 0:
        avg_nchet = 0
    else:
        avg_nchet = sum(nchet) / len(nchet)
    if (len(n_repeated) == 4 and len(repeated_2) == 2) + (abs(avg_chet - avg_nchet) > 50) == 1:
        counter += 1
print(counter)

#276
# snumber = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     n_repeated = [x for x in m if m.count (x) == 1 ]
#     repeated_3 = [x for x in m if m.count (x) == 3 ]
#     if len(n_repeated) == 1 and len(set(repeated_3)) == 2:
#         if n_repeated[0] <= max (set(repeated_3)):
#             print(snumber, max(set(repeated_3)))
#     snumber += 1
#Ответ 14

#273
# str_number = 1
# for stroka in open("C:/Users/Артем/Desktop/tgh.txt"):
#     m = [int(x) for x in stroka.split()]
#     n_repeated = [x for x in m if m.count (x) == 1 ]
#     repeated_3 = [x for x in m if m.count (x) == 3 ]
#     if len(n_repeated) == 1 and len(set(repeated_3)) == 2:
#         if n_repeated[0] <= max(set(repeated_3)):
#             print(str_number, min(set(repeated_3)))
#     str_number += 1

#Ответ 27
