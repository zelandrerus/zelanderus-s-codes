#251, 253, 280, 282

# 251
# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if (w and ((y <= x) <= z)) == 1:
#         print(z, w, y, x)

# 253
# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if ((not x) and ((z <= y) <= w)) == 1:
#         print(w, x, z, y)

# 280
from itertools import product

for x, y, z, w in product(range(2), repeat=4):
    if ((y <= (not (x <= z))) or w) == 0:
        print(x, z, y, w)


# 282
# from itertools import product
#
# for x, y, z, w in product(range(2), repeat=4):
#     if (((not x) and y and z and (not w)) or ((not x) and y and (not z) and (not w)) or (x and y and z and (not w))) == 1:
#         print(x, w, z, y)