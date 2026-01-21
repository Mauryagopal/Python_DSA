def sum_digit(a):
    s = 0
    while a > 0:
        s += a % 10
        a //= 10
    return s

print(sum_digit(115111))  # 2

