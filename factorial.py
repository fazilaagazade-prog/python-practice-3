def factorial(n):
    if n % 1 != 0:
        raise TypeError("Yalnız tam ədəd qəbul olunur")
    if n < 0:
        raise ValueError("Mənfi ədədin faktorialı yoxdur")
    result = 1
    for i in range(1, int(n) + 1):
        result *= i
    return result

try:
    n = float(input("Ədəd daxil edin: "))
    print(factorial(n))
except TypeError as e:
    print(e)
except ValueError as e:
    print(e)