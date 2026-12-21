# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (((z <= x) <= (x == y)) or (not w)) == 0:
#         print(y, x, w, z)
#
#
# yxwz


# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (not (y <= (x == z)) and (w <= x)) == 1:
#         print(z, x, w, y)
#
#     # x z w y
#     # w z x y
#     #
# zxwy


# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (((z <= x) and (x <= y)) or (w == (z or x))) == 0:
#         print(w, x, y, z)
#
#     # w x y z
#     # w x z y -
#     # w y x z
#     # w y z x
#     # w z y x
#     # w z x y
# wxyz



# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (not(not(z <= y) or ( x == w) or x)) == 1:
#         print(x, y, z, w)
#
#     # z x y w -
#     # z y x w -
#     # x z y w -
#     # x y z w +
#     # y x z w -
#     # y z x w -
# xyzw



# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if ((((y <= (not x)) and y)== w) and z) == 1:
#         print(z, x, w, y)
#
#     # z y w x -
#     # z y x w
#     # z w y x
#     # z w x y
#     # z x w y
#     # z x y w



# from itertools import product
#
# for w, x, y, z in product(range(2), repeat=4):
#     if (y and (z == (w <= (x or z)))) == 1:
#         print(y, x, w, z)



#from itertools import product

#for w, x, y, z in product(range(2), repeat=4):
#    if (((x <= z) <= w) or (not y)) == 0:
#        print(y, z, x, w)





# 315, 316, 312, 304, 298, 287, 280, 231

# 315 +
# from itertools import product
#
# for z, x, y, w in product(range(2), repeat=4):
#    if (((y <= w) <= x) or (not z)) == 0:
#        print(z, y, w, x)

# 316 +
# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#    if ((z <= (not (y <= x))) or w) == 0:
#        print(z, y, x, w)

# 312 -
# from itertools import product
#
# for z, x, y, w in product(range(2), repeat=4):
#    if (not ((x <= w) <= (w == z)) and y) == 1:
#        print(z, w, y, x)

# 304 -

# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#    if (not (((not z) <= (not y)) <= x) <= (not w)) == 0:
#        print(x, y, z, w)

# 298 -

# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#    if (z <= ((w <= y) <= (z <= x))) == 0:
#        print(w, x, z, y)


# 287 +

# from itertools import product
#
# for z, x, y, w in product(range(2), repeat=4):
#    if ((x==(y<=z))and(y==(not (z<=w)))) == 1:
#        print(w, x, y, z)

# 280 +

# from itertools import product
#
# for z, x, y, w in product(range(2), repeat=4):
#     if (y<=(not(x<=z))or w) == 0:
#         print(x, z, y, w)




# 231
# from itertools import product

# for x, y, z, w in product(range(2), repeat=4):
#     if (((not x) <= y) and ((not y) == z) and w) == 1:
#         print(z, y, x, w)



#305
#
# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if ((w == (z <= y)) and x) == 0:
#         print(z, y, x, w)



#247

# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if ((not y) and (x == (w <= z))) == 0:
#         print(x, w, z, y)


#235

# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if (x <= ((w <= y) != z)) == 1:
#         print(z, y, x, w)

#239

# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if ((not y) and ((x <= w) != z)) == 0:
#         print(x, y, w, z)


#popkov

from itertools import product

for w, x, y, z in product(range(2), repeat=4):
    if (((w <= z) == (x <= (not y))) and (x or z)) == 0:
        print(z, x, y, w)