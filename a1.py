import sys


def remove_zero(s):
    i = 0
    while i < len(s)-1 and s[i] == '0':
        i += 1
    return s[i:]


def compare(a, b):
    a = remove_zero(a)
    b = remove_zero(b)

    if len(a) > len(b):
        return 1
    if len(a) < len(b):
        return -1

    if a > b:
        return 1
    if a < b:
        return -1
    return 0


# -------------------------
# School Method Addition
# -------------------------
def add(a, b, base):

    a = a[::-1]
    b = b[::-1]

    carry = 0
    res = ""

    n = max(len(a), len(b))

    for i in range(n):

        x = int(a[i]) if i < len(a) else 0
        y = int(b[i]) if i < len(b) else 0

        s = x + y + carry

        res = str(s % base) + res
        carry = s // base

    if carry > 0:
        res = str(carry) + res

    return remove_zero(res)


# -------------------------
# School Method Subtraction
# (assume a >= b)
# -------------------------
def subtract(a, b, base):

    a = a[::-1]
    b = b[::-1]

    borrow = 0
    res = ""

    for i in range(len(a)):

        x = int(a[i])
        y = int(b[i]) if i < len(b) else 0

        x = x - borrow

        if x < y:
            x += base
            borrow = 1
        else:
            borrow = 0

        res = str(x - y) + res

    return remove_zero(res)


def shift(num, k):
    if num == "0":
        return "0"
    return num + "0"*k


# -------------------------
# Karatsuba Multiplication
# -------------------------
def karatsuba(x, y, base):

    x = remove_zero(x)
    y = remove_zero(y)

    if len(x) == 1 and len(y) == 1:
        p = int(x) * int(y)
        if p < base:
            return str(p)
        return add(str(p//base), str(p%base), base)

    n = max(len(x), len(y))
    if n % 2 == 1:
        n += 1

    x = x.zfill(n)
    y = y.zfill(n)

    m = n // 2

    x1 = x[:-m]
    x0 = x[-m:]

    y1 = y[:-m]
    y0 = y[-m:]

    z2 = karatsuba(x1, y1, base)
    z0 = karatsuba(x0, y0, base)

    s1 = add(x1, x0, base)
    s2 = add(y1, y0, base)

    z1 = karatsuba(s1, s2, base)
    z1 = subtract(subtract(z1, z2, base), z0, base)

    part1 = shift(z2, 2*m)
    part2 = shift(z1, m)

    return remove_zero(add(add(part1, part2, base), z0, base))


# -------------------------
# School Method Division
# -------------------------
def divide(a, b, base):

    if b == "0":
        return "0"

    current = ""
    result = ""

    for digit in a:

        current = remove_zero(current + digit)

        count = 0

        while compare(current, b) >= 0:
            current = subtract(current, b, base)
            count += 1

        result += str(count)

    return remove_zero(result)


# -------------------------
# main
# -------------------------
line = sys.stdin.readline().strip()

I1, I2, B = line.split()
B = int(B)

sum_res = add(I1, I2, B)
mul_res = karatsuba(I1, I2, B)
div_res = divide(I1, I2, B)

print(sum_res, mul_res, div_res)
