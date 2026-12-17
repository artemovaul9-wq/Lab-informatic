import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 10, 1000])
y = np.log(np.exp(1 / (np.sin(x) + 1)) / (1.2 + 1 / 15)) / np.log(1 + x ** 2)
print(y)

a = 2
b = 1
x = np.linspace(0, 2 * np.pi, 10)

y1 = a * x + b
y2 = a * x ** 0.5 + b
y3 = a * np.sin(x) + b
y4 = a * np.sin(x) + b

plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.plot(x, y1, color='red', marker='^', label='y = ax + b')
plt.grid()
plt.legend()

plt.subplot(2, 2, 2)
plt.plot(x, y2, color='green', marker='o', label='y = a * x^0.5 + b')
plt.grid()
plt.legend()

plt.subplot(2, 2, 3)
plt.plot(x, y3, color='blue', marker='+', label='y = a * sin(x) + b')
plt.grid()
plt.legend()

plt.subplot(2, 2, 4)
plt.plot(x, y4, color='blue', marker='*', label='y = a * sin(x) + b')
plt.grid()
plt.legend()

plt.show()

with open('browsers.txt', 'r') as file:
    lines = file.readlines()

lines = [line.rstrip() for line in lines]

names = []
counts = []

for browser in lines:
    if browser not in names:
        names.append(browser)
        counts.append(lines.count(browser))

plt.bar(names, counts)
plt.xlabel('Браузер')
plt.ylabel('Количество пользователей')
plt.title('Распределение браузеров')
plt.show()

plt.pie(counts, labels=names, autopct='%1.1f%%')
plt.title('Распределение браузеров')
plt.show()
