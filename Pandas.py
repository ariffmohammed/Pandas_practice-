import numpy as np
import pandas as pd

a = np.array([1, 2, 3, 4, 5])
b = np.array([6, 7, 8, 9, 10])

print("NumPy Arrays:")
print(a)
print(b)

print("\nMath Operations:")
print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)
print("Divide:", a / b)

print("\n2D Array (Student Exam Scores):")
students = np.array([
    [80, 75, 90, 85],
    [50, 60, 55, 65],
    [90, 95, 88, 85],
    [30, 40, 35, 45]
])

print(students)
print("Shape:", students.shape)
print("Overall Mean:", students.mean())
print("Each Student Average:", students.mean(axis=1))
print("First Row:", students[0, :])
print("First Column:", students[:, 0])
print("Specific Cell (row 2, col 1):", students[2, 1])

data = {
    'name': ['Ali', 'Raj', 'Sam', 'Priya'],
    'attendance': [90, 50, 80, 30],
    'study_hours': [8, 3, 7, 1],
    'passed': [1, 0, 1, 0]
}

df = pd.DataFrame(data)

print("\n\nPandas DataFrame:")
print(df)

print("\nAttendance Column:")
print(df['attendance'])

print("\nFirst Row:")
print(df.iloc[0])

print("\nLast Row:")
print(df.iloc[-1])

print("\nStudents Who Passed:")
print(df[df['passed'] == 1])

print("\nStudents With Attendance Above 60:")
print(df[df['attendance'] > 60])

print("\nStudents With Study Hours Below 5:")
print(df[df['study_hours'] < 5])

print("\nAverage Attendance:", df['attendance'].mean())
print("Average Study Hours:", df['study_hours'].mean())

print("\nAll Students Result:")
for i in range(len(df)):
    if df.iloc[i]['passed'] == 1:
        print(df.iloc[i]['name'], "passed")
    else:
        print(df.iloc[i]['name'], "failed")
