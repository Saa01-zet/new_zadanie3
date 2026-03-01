import random

numbers = []
for i in range(10):
    numbers.append(random.randint(1, 100))

print("Исходный список:", numbers)

maximum = numbers[0]
for num in numbers:
    if num > maximum:
        maximum = num

minimum = numbers[0]
for num in numbers:
    if num < minimum:
        minimum = num

summa = 0
for num in numbers:
    summa += num
srednee = summa / len(numbers)

chetnye = []
for num in numbers:
    if num % 2 == 0:
        chetnye.append(num)

print("МАКСИМАЛЬНОЕ ЧИСЛО:", maximum)
print("МИНИМАЛЬНОЕ ЧИСЛО:", minimum)
print("СРЕДНЕЕ ЗНАЧЕНИЕ:", srednee)
print("СПИСОК ТОЛЬКО ЧЕТНЫХ ЧИСЕЛ:", chetnye)