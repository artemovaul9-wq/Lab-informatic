number = int(input('Введите число в пятеричной системе: '), base=5)
digits = []

while number != 0:
    last_digit = number % 5
    digits.append(last_digit)
    number = number // 5

print(digits)

n = int(input('Введите натуральное число: '))
count = 0

while n > 0:
    n = n // 10
    count += 1

print(count)

a = float(input('Введите первое число: '))
b = float(input('Введите второе число: '))

if a > b:
    print(a)
else:
    print(b)

month = int(input('Введите номер месяца: '))

if month >= 1 and month <= 12:
    if month <= 6:
        if month == 1:
            print('Январь')
        elif month == 2:
            print('Февраль')
        elif month == 3:
            print('Март')
        elif month == 4:
            print('Апрель')
        elif month == 5:
            print('Май')
        else:
            print('Июнь')
    else:
        if month == 7:
            print('Июль')
        elif month == 8:
            print('Август')
        elif month == 9:
            print('Сентябрь')
        elif month == 10:
            print('Октябрь')
        elif month == 11:
            print('Ноябрь')
        else:
            print('Декабрь')
else:
    print('Некорректный ввод')

if month == 1:
    print('Январь')
elif month == 2:
    print('Февраль')
elif month == 3:
    print('Март')
elif month == 4:
    print('Апрель')
elif month == 5:
    print('Май')
elif month == 6:
    print('Июнь')
elif month == 7:
    print('Июль')
elif month == 8:
    print('Август')
elif month == 9:
    print('Сентябрь')
elif month == 10:
    print('Октябрь')
elif month == 11:
    print('Ноябрь')
elif month == 12:
    print('Декабрь')
else:
    print('Некорректный ввод')

for i in range(10, 81, 7):
    if i % 3 != 0:
        print(i)

def IsPrime(n):
    d = 2
    while d * d <= n and n % d != 0:
        d += 1
    return d * d > n

n = int(input('Введите число для проверки на простоту: '))
if IsPrime(n):
    print('Число простое')
else:
    print('Число составное')

def factorize(n):
    d = 2
    factors = []
    while d ** 2 <= n:
        if n % d == 0:
            n //= d
            factors.append(d)
        else:
            d += 1
    if n != 1:
        factors.append(n)
    return factors

n = int(input('Введите число для разложения на множители: '))
print(factorize(n))

a = [5 * 3.9 ** i for i in range(7)]
print(a)

n = int(input('Введите число: '))
factors = factorize(n)
print(factors)
print('Количество простых делителей:', len(factors))
