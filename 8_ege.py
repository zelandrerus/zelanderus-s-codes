# from itertools import product
#
# words = map(''.join, product('ЕЛНОСЦ', repeat=6))
#
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 != 0 and word[0] not in 'ЦН':
#         if word.count("Ц") == word.count("Н") == 1:
#             print(ind, word)
#38619

#
# from itertools import product
#
# words = map(''.join, product('ВЕКОТЦ', repeat=6))
#
# counter = 0
# for ind, word in enumerate(words, 1):
#     if ind % 2 != 0 and 'В' not in word and "Е" not in word and "К" not in word:
#         if word.count("Т") == 2 and word.count("Ц") == 1:
#             counter += 1
# print(counter)
#20


# from itertools import product
#
# words = map(''.join, product('АЕЛНПР', repeat=6))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 != 0 and "Р" not in word and "П" not in word:
#         if word.count("А") == 2 and word.count("Н") == 1:
#             print(ind, word)



#435+, 436+, 437+, 438+, 439+, 440+, 452+, 470-(69), 502-(73), 232+

#435

# from itertools import product
#
# words = map(''.join, product('БДЕКНТЦЧЭ', repeat=6))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 == 0 and "Н" != word[0] and "Н" != word[-1] and word.count('Е') >= 3:
#         print(ind, word)

#ответ 912 ББДЕЕЕ


#436

# from itertools import product
#
# words = map(''.join, product('ДЖЗОУФЧЮЯ', repeat=6))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 != 0 and "У" != word[0] and "У" != word[-1]:
#         if word.count("Ю") == 2 and "ЮЮ" in word:
#             print(ind, word)
# Ответ 71 ДДДЮЮД


#437
# from itertools import product
#
# nums = map(''.join, product('0123456789', repeat=5))
#
# counter = 0
# for num in nums: # можно здесь сделать срез с пятизначных
#     number = str(int(num))
#     if number.count('2') == 1 and len(number) == 5:
#         index = number.find('2')
#         if index == 0 and int(number[index + 1]) % 2 != 0:
#             counter += 1
#         if (index == len(number) - 1) and int(number[index - 1]) % 2 != 0:
#             counter += 1
#         if (0 < index < (len(number) - 1)) and int(number[index - 1]) % 2 != 0 and int(number[index + 1]) % 2 != 0:
#             counter += 1
#
# print(counter)
#ответ 12510



#438

# from itertools import product
#
# nums = map(''.join, product('012345678', repeat=6))
#
# counter = 0
# for num in nums:
#     if num.count('4') == 1 and (100000 <= int(num) <= 999999):
#         index = num.find('4')
#         if index == 0 and int(num[index + 1]) % 2 == 0:
#             counter += 1
#         if (index == len(num) - 1) and int(num[index - 1]) % 2 == 0:
#             counter += 1
#         if (0 < index < (len(num) - 1)) and int(num[index - 1]) % 2 == 0 and int(num[index + 1]) % 2 == 0:
#             counter += 1
# print(counter)
#ответ 58368


#439

# from itertools import product
#
# words = map(''.join, product('БНПЭ', repeat=4))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 == 0 and "П" != word[0] and "У" != word[-1]:
#         if "ЭЭ" not in word:
#             print(ind, word)
#
# Ответ 238 ЭПЭН


# 440
#
# from itertools import product
#
# counter = 0
# words = map(''.join, product('БЖОУФЦЮ', repeat=4))
#
# for ind, word in enumerate(words, 1):
#     if ind % 2 == 0 and (word[0] + word[1] == "ЖО"):
#         counter += 1
# print(counter)
#
# ответ 25


#452
#
# from itertools import product
#
# nums = map(''.join, product('012345678', repeat=7))
#
# counter = 0
# for num in nums:
#     if 1000000 <= int(num) <= 9999999:
#         if int(num[0]) % 2 == 0 and int(num[-1]) % 3 != 0 and num.count('6') >= 1:
#             counter += 1
#
# print(counter)

#Ответ 827352


#470
#
#
# from itertools import product
#
# nums = map(''.join, product('0123456789ABCDEFGHIJKLMNO', repeat=4))
#
# counter = 0
# for num in nums:
#     if num[0] != '0':
#         flag = True
#         for i in range(len(num)-1):
#             x, y = num[i], num[i + 1]
#             if int(x, 25) % 2 == int(y, 25) % 2:
#                 flag = False
#         if flag:
#             if sum([int(x, 25) for x in num]) % 5 == 0:
#                 counter += 1
# print(counter)

#502

from itertools import product

nums = map(''.join, product('0123456789ABCDE', repeat=4))

counter = 0
for num in nums:
    if num[0] != '0' and num.count('5') == 2:
        flag = True
        for i in range(len(num) -1):
            x, y = num[i], num[i + 1]
            if x == y:
                flag = False

        if flag:
            counter += 1

print(counter)


#232

# from itertools import product
#
# nums = map(''.join, product('012345678', repeat=7))
#
# counter = 0
# for num in nums:
#     if 1000000 <= int(num) <= 9999999:
#         if num[0] not in '26' and num[-1] != num[-2]:
#             print(num)
#             counter += 1
# print(counter)

#ответ 2834352