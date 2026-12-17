import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

a = np.array([(14, 23, 31, 14, 55, 36, 87, 118, 91)])

kelvin = a + 273.15
fahrenheit = a * 9 / 5 + 32

print(kelvin)
print(fahrenheit)

A = np.array([[1.0, 2.0, 3.0],
              [4.0, 5.0, 6.0]])
B = np.array([[11.0, 12.0],
              [13.0, 14.0],
              [15.0, 16.0]])

print(A @ B)
print(A.dot(B))

C = np.zeros((2, 2))

for i in range(2):
    for j in range(2):
        for k in range(3):
            C[i][j] += A[i][k] * B[k][j]

print(C)

A = np.array([[2.0, 3.0, 4.0],
              [1.0, -1.0, 1.0],
              [2.0, 6.0, -3.0]])
y = np.array([5.0, 3.0, 4.0])

print(np.linalg.inv(A) @ y)

B = np.array([[11.0, 12.0, 13.0],
              [14.0, 15.0, 16.0],
              [17.0, 18.0, 19.0]])

print(np.linalg.det(B))
print(np.linalg.matrix_rank(B))
print(np.linalg.eig(B)[0])

def quadratic(a, b, c):
    D = b ** 2 - 4 * a * c
    if D > 0:
        x1 = (-b + np.sqrt(D)) / (2 * a)
        x2 = (-b - np.sqrt(D)) / (2 * a)
        return x1, x2
    elif D == 0:
        x = -b / (2 * a)
        return x,
    else:
        return 'Нет действительных корней'

print(quadratic(1, -5, 6))

def f1(x):
    return np.exp(-x ** 2)

def f2(x):
    return np.sin(x ** 2) + np.cos(x ** 2)

def f3(x):
    return x ** 3

print(quad(f1, 0, np.inf))
print(quad(f2, 0, 10))
print(quad(f3, -2, 2))

values = np.random.exponential(1, 1000)

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.hist(values, 5)
plt.title('bins = 5')

plt.subplot(2, 3, 2)
plt.hist(values, 10)
plt.title('bins = 10')

plt.subplot(2, 3, 3)
plt.hist(values, 20)
plt.title('bins = 20')

plt.subplot(2, 3, 4)
plt.hist(values, 50)
plt.title('bins = 50')

plt.subplot(2, 3, 5)
plt.hist(values, 100)
plt.title('bins = 100')

plt.show()
