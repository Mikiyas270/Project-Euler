from math import factorial, ceil
n = 1000000
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
ans = 0

for i in range(9, -1, -1):
    index = ceil(n/factorial(i)) - 1
    ans += digits[index] * 10 ** i
    n = n - index*factorial(i)
    digits.pop(index)

print(ans)
