# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# max_summ = float('-inf')
# min_num_33 = min([x for x in nums if x > 0 and x % 33 == 0])
# k = 0
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i+ 1]
#
#     if (a != b) and (abs(a - b) % min_num_33 == 0):
#         k += 1
#         if a + b >= max_summ:
#             max_summ = a + b
# print(k, max_summ)


#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# k = 0
# max_summ = float('-inf')
# max_with9 = max([x for x in nums if str(x)[-1] == '9' and len(str(abs(x))) == 4])
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((str(a)[-1] == '9' and len(str(abs(a))) == 4) + (str(b)[-1] == '9' and len(str(abs(b))) == 4) + (str(c)[-1] == '9' and len(str(abs(c))) == 4)) == 2:
#         if a + b + c < max_with9:
#             k += 1
#             if a + b + c > max_summ:
#                 max_summ = a + b + c
#
# print(k, max_summ)



# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# k = 0
# max_summ = float('-inf')
# max_end28 = max([x for x in nums if str(x)[-2:] =='28'])
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if (len(str(abs(a))) == 3) + (len(str(abs(b))) == 3) + (len(str(abs(c))) == 3) > 0:
#         if 0 < (a + b + c) / 3 < max_end28:
#             k += 1
#             if a + b + c > max_summ:
#                 max_summ = a + b + c
#
#
# print(k, max_summ)

#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# k = 0
# max_summ = float('-inf')
# min_end152 = min([x for x in nums if str(x)[-3:] == '152'])
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i + 1]
#     if a + b < abs(min_end152):
#         k += 1
#         if abs(a) + abs(b) > max_summ:
#             max_summ = abs(a) + abs(b)
#
# print(k, max_summ)



# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# k = 0
# max_summ = float('-inf')
# max_5len = max([x for x in nums if (len(str(abs(x))) == 5) and str(x)[-2:] == '37'])
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i + 1]
#     if (len(str(abs(a))) == 5) + (len(str(abs(b))) == 5) == 1:
#         if (a + b) ** 2 > max_5len ** 2:
#             k += 1
#             if a + b > max_summ:
#                 max_summ = a + b
#
# print(k, max_summ)



#470
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# minn = min([x for x in nums if x > 0 and x % 123 == 0])
# max_sum = float('-inf')
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i + 1]
#     if (a + b) < minn:
#         found_pairs += 1
#         if (a + b) >= max_sum:
#             max_sum = (a + b)
#
# print(found_pairs, abs(max_sum))
# Ответ: 5001 195618


#471

# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# maxx = max([x for x in nums if str(x)[-2:] == '33'])
# max_sum = float('-inf')
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if (((len(str(abs(a))) == 2) + (len(str(abs(b))) == 2) + (len(str(abs(c))) == 2)) == 2) and ((a + b + c) ** 2 < maxx):
#         found_pairs += 1
#         if (a + b + c) >= max_sum:
#             max_sum = (a + b + c)
#
# print(found_pairs, max_sum)
# Ответ: 39 110



#472

# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# minn = min([x for x in nums if x > 0 and x % 33 == 0])
# max_sum = float('-inf')
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i + 1]
#     if (a != b) and (abs(a - b) % minn == 0):
#         found_pairs += 1
#         if (a + b) >= max_sum:
#             max_sum = (a + b)
#
# print(found_pairs, max_sum)
# Ответ: 33 164160



#473

# def check(a):
#     return str(a)[-1] == '9' and len(str(abs(a))) == 4
#
#
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# maxx = max([x for x in nums if check(x)])
# max_sum = float('-inf')
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if  check(a) + check(b) + check(c) == 2 and (a + b + c) < maxx:
#         found_pairs += 1
#         if (a + b + c) >= max_sum:
#             max_sum = (a + b + c)
#
# print(found_pairs, max_sum)
# Ответ: 162 9985


#474

# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# maxx = len([x for x in nums if x % 100 == 0])
# max_sum = float('-inf')
# for i in range(len(nums) - 2):
#     a, b = nums[i], nums[i + 1]
#     if ((a < 0) + (b < 0)) > 0 and (a + b) < maxx:
#         found_pairs += 1
#         if (a + b) >= max_sum:
#             max_sum = (a + b)
#
# print(found_pairs, max_sum)
# Ответ: 4963 93



#475
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# maxx = max([x for x in nums if str(x)[-1] == '3' and len(str(abs(x))) == 4])
# max_sum = float('-inf')
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((str(a)[-1] == '3' and (len(str(abs(a))) == 4)) + (str(b)[-1] == '3' and (len(str(abs(b))) == 4)) + (str(c)[-1] == '3' and (len(str(abs(c))) == 4))) == 2 and (a + b + c) > maxx:
#         if (a + b + c) > maxx:
#             found_pairs += 1
#             if (a + b + c) >= max_sum:
#                 max_sum = (a + b + c)
#
# print(found_pairs, max_sum)
# Ответ: 3042 104796




#397
# def divisible(a, b, c):
#     lst = [a, b, c]
#     by_eleven = 0
#     by_three = 0
#     for i in lst:
#         if i % 11 == 0:
#             by_eleven += 1
#         if i % 3 == 0:
#             by_three += 1
#     return by_eleven > by_three



# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# ends_with_271 = [x for x in nums if str(x)[-3:] == '271']
# avg = sum(ends_with_271) / len(ends_with_271)
# min_sum = float('inf')
#
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if  0 < ((len(str(abs(a))) == 3) + (len(str(abs(b))) == 3) + (len(str(abs(c))) == 3)) <= 2 and divisible(a, b ,c) and min(a, b, c) > avg:
#         found_pairs += 1
#         if (a + b + c) <= min_sum:
#             min_sum = (a + b + c)
#
# print(found_pairs, min_sum)
# Ответ: 126 10762


#399 -
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# minn = min([x for x in nums if len(str(abs(x))) == 3 and str(abs(x))[0] == '5'])
# max_sum = float('-inf')
#
# for i in range(len(nums) - 1):
#     a, b = nums[i], nums[i + 1]
#     if ((str(a)[-1] == '4') + (str(b)[-1] == '4')) == 1 and ((a + b) % minn != 0):
#         found_pairs += 1
#         if (a + b) >= max_sum:
#             max_sum = (a + b)
#
# print(found_pairs, max_sum)


#360
# def opposite(a, b, c):
#     return (abs(a) == abs(b) and a != b) + (abs(b) == abs(c) and b != c) + (abs(a) == abs(c) and a != c)
#
#
# def mult(a):
#     x = 1
#     for digit in str(abs(a)):
#         x *= int(digit)
#     return x
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# min_mul = float('inf')
# found_pairs = 0
# maxx = max([x for x in nums if str(mult(x))[-2:] == '42'])
#
# for i in range(len(nums) -2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if opposite(a, b, c) > 0 and (a + b + c) < maxx:
#         found_pairs += 1
#         if abs(a) == abs(b) and a != b and abs(a * b) < min_mul:
#             min_mul = abs(a * b)
#         if abs(b) == abs(c) and c != b and abs(c * b) < min_mul:
#             min_mul = abs(c * b)
#         if abs(a) == abs(c) and a != c and abs(a * c) < min_mul:
#             min_mul = abs(a * c)
#
# print(found_pairs, min_mul)





#
# # 426
# def check(a):
#     return len(str(abs(a))) == 5 and str(a)[-2:] == '43'
#
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# maxx = max([x for x in nums if len(str(abs(x))) == 5 and str(x)[-2:] == '43'])
# min_sum = float('inf')
#
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if (check(a) + check(b) + check(c)) > 0:
#         if (a ** 2 + b ** 2 + c ** 2) <= maxx ** 2:
#             found_pairs += 1
#             if (a ** 2 + b ** 2 + c ** 2) < min_sum:
#                 min_sum = (a ** 2 + b ** 2 + c ** 2)
#
# print(found_pairs, min_sum)






#427
# import math
#
# def check_len_three(x):
#     return len(str(abs(x))) == 4
#
# def check_max_el(x):
#     return str(max_element_mod)[-1] == str(x)[-1]
#
# def check_ending(x):
#     return str(max_element)[-1] == str(x)[-1]
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# summ = 0
# max_element_mod = max([abs(x) for x in nums])
# max_element = max([x for x in nums])
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((check_len_three(a) + check_len_three(b) + check_len_three(c)) > 0) and ((check_max_el(a) + check_max_el(b) + check_max_el(c)) < 2) and ((check_ending(a) + check_ending(b) + check_ending(c)) > 0):
#         found_pairs += 1
#         summ += (a + b + c)
#
# avg = math.floor(summ / found_pairs)
# print(found_pairs, avg)

# Ответ 605 8982




#428

# import math
#
# def check_len_three(x):
#     return len(str(abs(x))) == 4
#
# def eleven_div_check(x):
#     return x % 11 == min_element % 11
#
# def seven_div_check(x):
#     return x % 7 == max_element % 7
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# found_pairs = 0
# summ = 0
# min_element = min([x for x in nums])
# max_element = max([x for x in nums])
#
# for i in range(len(nums) -2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((check_len_three(a) + check_len_three(b) + check_len_three(c)) > 0) and ((eleven_div_check(a) + eleven_div_check(b) + eleven_div_check(c)) < 2) and ((seven_div_check(a) + seven_div_check(b) + seven_div_check(c)) > 1):
#         found_pairs += 1
#         summ += (a + b + c)
# avg = math.floor(summ / found_pairs)
# print(found_pairs, avg)
# ответ 589 38508




#433

# def more_than_zero(a, b, c):
#     return (a > 0 and b > 0 and c > 0) or (a < 0 and b < 0 and c < 0) or (a == 0 and b == 0 and c == 0)
#
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# minn = float('inf')
# found_pairs = 0
# ends_with_fifteen = min([x for x in nums if (str(abs(x))[-2:] == '15') and len(str(abs(x))) == 3])
# for i in range(len(nums) -2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if more_than_zero(a, b, c) and ((min(a, b, c) * max(a, b, c)) > ends_with_fifteen ** 2):
#         found_pairs += 1
#         if max(a, b, c) * min(a, b, c) < minn:
#             minn = max(a, b, c) * min(a, b, c)
# print(found_pairs, minn)
#
# ответ 3507 863808



#434

# def len_four_check(x):
#     return len(str(abs(x))) == 4 and str(abs(x))[-1] == '6'
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# maxx = float('-inf')
# found_pairs = 0
# min_element = min([x for x in nums if x > 0 and len(str(abs(x))) == 4 and str(abs(x))[-1] == '6'])
# for i in range(len(nums) -2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((len_four_check(a) + len_four_check(b) + len_four_check(c)) == 1) and (a + b + c) <= min_element:
#         found_pairs += 1
#         if (a + b + c) >= maxx:
#             maxx = (a + b + c)
# print(found_pairs, maxx)
#
# ответ 507 1042



#442, 448, 461, 281

#442--

# summ = 0
# #
# def more_than_max(a, b, c, d):
#     return (a > max_element) + (b > max_element) + (c > max_element) + (d > max_element)
#
# def same_in_end(x):
#     return str(abs(x))[-2] == str(abs(x))[-1]
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# summ = 0
# found_pairs = 0
# max_element = max([x for x in nums if str(x)[-2:] == "37"])
# for i in range(len(nums) -3):
#     a, b, c, d = nums[i], nums[i + 1], nums[i + 2], nums[i + 3]
#     if (more_than_max(a, b, c, d) == 2) and ((same_in_end(a) + same_in_end(b) + same_in_end(c) + same_in_end(d)) == 1):
#         found_pairs += 1
#         if same_in_end(a):
#             summ += a
#         elif same_in_end(b):
#             summ += b
#         elif same_in_end(c):
#             summ += c
#         elif same_in_end(d):
#             summ += d
#
# print(found_pairs, summ)


#448

# def check(x):
#     return len(str(abs(x))) == 3 and x % 2 == 0
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# minn = float('inf')
# found_pairs = 0
# min_element = min([x for x in nums if x > 0 and len(str(x)) == 4])
# for i in range(len(nums) - 2):
#     a, b, c = nums[i], nums[i + 1], nums[i + 2]
#     if ((check(a) + check(b) + check(c)) >= 2) and (a + b + c) >= min_element:
#         found_pairs += 1
#         if (a + b + c) < minn:
#             minn = (a + b + c)
# print(found_pairs, minn)
#
# ответ 16 1571


#461
# def amount_of_ones(x):
#     return bin(x)[1:].count('1')
#
# def range_check(x):
#     return 0 <= x <= 255
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# max_summ = float('-inf')
# summ = 0
# found_pairs = 0
# for i in range(len(nums) -3):
#     a, b, c, d = nums[i], nums[i + 1], nums[i + 2], nums[i + 3]
#     if (range_check(a) + range_check(b) + range_check(c) + range_check(d)) == 4:
#         if (amount_of_ones(a) + amount_of_ones(b) + amount_of_ones(c) + amount_of_ones(d)) % 7 == 0:
#             found_pairs += 1
#             if (a + b + c + d) >= max_summ:
#                 max_summ = a + b + c + d
# print(found_pairs, max_summ)
#
# ответ 19 738


#281
# def is_ar_progression(a, b, c):
#     return (b - a) > 0 and (c - b == b - a)
#
# def is_ge_progression(a, b, c):
#     if a > 0 and b > a and c > b:
#         if b % a == 0:
#             q = b // a
#             if b * q == c:
#                 return True
#     return False
#
# with open("C:/Users/Артем/Desktop/tgh.txt") as file:
#     nums = [int(num) for num in file]
#
# max_summ = float('-inf')
# summ = 0
# found_pairs = 0
# for i in range(len(nums) -5):
#     a, b, c, d, e, f = nums[i], nums[i + 1], nums[i + 2], nums[i + 3], nums[i + 4], nums[i + 5]
#     if (is_ar_progression(a, b, c) and is_ge_progression(d, e, f)) or (is_ar_progression(d, e, f) and is_ge_progression(a, b, c)):
#         found_pairs += 1
#         summ = a + b + c + d + e + f
#         if summ >= max_summ:
#             max_summ = summ
# print(found_pairs, max_summ)
#
#
# ответ 24 27600





