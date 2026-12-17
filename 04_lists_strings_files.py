import matplotlib.pyplot as plt

def list_sum(numbers):
    s = 0
    for number in numbers:
        s += number
    return s

def list_min_max(numbers):
    return max(numbers), min(numbers)

def count_primes(numbers):
    count = 0
    for n in numbers:
        if n > 1:
            d = 2
            while d * d <= n and n % d != 0:
                d += 1
            if d * d > n:
                count += 1
    return count

numbers = [2, 3, 4, 5, 6, 7, 8, 9, 11]
print(list_sum(numbers))
print(list_min_max(numbers))
print(count_primes(numbers))

students = [
    {'name': 'Иван', 'grade': 85},
    {'name': 'Анна', 'grade': 94},
    {'name': 'Пётр', 'grade': 72},
    {'name': 'Мария', 'grade': 88}
]

students_by_grade = sorted(students, key=lambda student: student['grade'], reverse=True)
best_student = max(students, key=lambda student: student['grade'])
worst_student = min(students, key=lambda student: student['grade'])
students_by_name = sorted(students, key=lambda student: student['name'])

print(students_by_grade)
print(best_student)
print(worst_student)
print(students_by_name)

def is_palindrome(word):
    return word == word[::-1]

def remove_commas(string):
    return string.replace(',', '')

def count_a(string):
    return string.lower().count('а')

print(is_palindrome('казак'))
print(remove_commas('один,два,три'))
print(count_a('Мама мыла раму'))

grades = [4, 5, 3, 4, 5, 5, 3, 4, 2, 5, 4, 3]
grade_values = []
grade_counts = []

for grade in grades:
    if grade not in grade_values:
        grade_values.append(grade)
        grade_counts.append(grades.count(grade))

plt.bar(grade_values, grade_counts)
plt.xlabel('Оценка')
plt.ylabel('Частота')
plt.title('Частотный анализ оценок')
plt.show()

with open('students.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

students = []
grades = []

for line in lines:
    parts = line.strip().split(',')
    if len(parts) == 3:
        name = parts[0]
        surname = parts[1]
        grade = float(parts[2])
        students.append([name, surname, grade])
        grades.append(grade)

average = sum(grades) / len(grades)

with open('results.txt', 'w', encoding='utf-8') as file:
    for student in students:
        if student[2] > average:
            file.write(student[0] + ',' + student[1] + ',' + str(student[2]) + '\n')

print('Средний балл:', average)
