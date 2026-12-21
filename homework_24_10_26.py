#Пятые номера

# 404

def f(x):
    if x == 0:
        return "0"
    s = ''
    while x > 0:
        s = str(x % 4) + s
        x = x // 4
    return s

min_R = float('inf')
for n in range(0, 10000):
    r = f(n)
    if sum([int(x) for x in r]) % 3 == 0:
        r = r.replace('0', 'a') #2
        r = r.replace('2', '0')
        r = r.replace('a', '2')
        r = '32' + r
    else:
        r = r + '33'
        r = r[0] + '1' + '0' + r[3:] 
    R = int(r, 4)

    if R > 320 and R <= min_R:
        min_R = R
        print(n, min_R)


#Ответ: 31



#405

#def f(x):
#    if x == 0:
#        return "0"
#    s = ''
#    while x > 0:
#        s = str(x % 3) + s
#        x = x // 3
#    return s

#min_R = float('inf')
#for n in range(0, 10000):
#    r = f(n)
#    if sum([int(x) for x in r]) % 4 == 0:
#        r = r.replace('1', 'a') #2
#        r = r.replace('2', '1')
#        r = r.replace('a', '2')
#        r = '10' + r
#    else:
#        r = r + '20'
#        r = r[0] + '0' + '2' + r[3:] 
#    R = int(r, 4)

#    if R > 302 and R <= min_R:
#        min_R = R
#        print(n, min_R)

#Ответ : 26






# 565, 566, 567, 404, 405, 226, 214

#565

#def f(x, a):
#    return (((x % 2 == 0) <= (x % 5 != 0)) or (x + a >= 70))

#for a in range(1, 10000):
#    if all(f(x, a) == 1 for x in range(1, 10000)):
#        print(a)

#Ответ : 60


#566

#def f(x, a):
#    return ((x % a == 0) or ((70 <= x <= 90) <= (x % 22 != 0)))

#for a in range(1, 100000):
#    if all(f(x, a) == 1 for x in range(1, 100000)):
#        print(a)

#Ответ : 88



#567

#from itertools import product

#def f(x, y, a):
#    return ((x + y <= 30) or (y <= x + 2) or (y >= a))

#for a in range(0, 10000):
#    if all(f(x,y, a) == 1 for x, y in product(range(1, 100), repeat=2)):
#        print(a)
        
#Ответ : 17

#404

#from itertools import product

#def f(x, y, a):
#    return ((75 != 2 * x + 3 * y) or (a > 3 * x) or (a > 2 * y))


#for a in range(0, 10000):
#    if all(f(x, y, a) == 1 for x, y in product(range(0, 10000), repeat=2)):
#        print(a)

#Ответ : 35



#405

#from itertools import product

#def f(x, y, a):
#    return ((5 * x - 6 * y < a) or (x - y > 30))

#for a in range(0, 10000):
#    if all(f(x, y, a) == 1 for x, y, in product(range(0, 10000), repeat=2)):
#        print(a)

#Ответ : 151



#226

#def f(x, a):
#    return (((x & a != 0) <= (x & 39 == 7)) or (x & 30 != 6))

#for a in range(1, 100000):
#    if all(f(x, a) == 1 for x in range(1, 100000)):
#        print(a)
#Ответ : 24



#214

#def f(x, a):
#    return ((((x & 56 != 0) <= (x & 18 !=0)) or (x & a != 0)) <= ((x & a == 0) and(x & 43 != 0)))

#for a in range(10, 51):
#    if all(f(x, a) == 0 for x in range(1, 100000)):
#        print(a)
#Ответ : 47
