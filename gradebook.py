# Name: simer dargan
# Date: 3/12/2025
# Project Title: Gradebook Analyzer

import csv

# TASK 2: Data Entry or CSV Import
def manual_entry():
    students = []
    marks = []
    print("\nEnter student data:")

    while True:
        name = input("Name: ").strip()
        score = float(input("Marks: ").strip())  # convert to float
        students.append(name)
        marks.append(score)

        a = input("Do you want to continue to enter data? (yes/no): ").lower().strip()
        if a == "no":
            break

    return students, marks


def load_csv(path):
    students = []
    marks = []
    try:
        with open(path, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) < 2:
                    continue
                name = row[0].strip()
                score = float(row[1])
                students.append(name)
                marks.append(score)
    except FileNotFoundError:
        print("File not found!")
    except ValueError:
        print("Invalid data in CSV!")
    return students, marks


# TASK 3: Statistical Analysis Functions
def average(marks):
    return sum(marks) / len(marks) if marks else 0

def median(marks):
    s = sorted(marks)
    n = len(s)
    if n == 0:
        return 0
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    else:
        return (s[mid-1] + s[mid]) / 2

def max_score_student(students, marks):
    m = max(marks)
    i = marks.index(m)
    return students[i], m

def min_score_student(students, marks):
    m = min(marks)
    i = marks.index(m)
    return students[i], m

# TASK 4: Grade Assignment and Distribution
def assign_grade(score):
    if score >= 90: 
        return "A"
    elif score >= 80: 
        return "B"
    elif score >= 70: 
        return "C"
    elif score >= 60: 
        return "D"
    else: 
        return "F"

def grade_list(marks):
    return [assign_grade(m) for m in marks]

def grade_distribution(grades):
    dist = {"A":0,"B":0,"C":0,"D":0,"F":0}
    for g in grades:
        dist[g] += 1
    return dist

# TASK 5: Pass/Fail Filter with List Comprehension
def pass_fail(students, marks):
    passed = [students[i] for i in range(len(marks)) if marks[i] >= 40]
    failed = [students[i] for i in range(len(marks)) if marks[i] < 40]
    return passed, failed

# TASK 6: Results Table
def print_table(students, marks, grades):
    print("\nName\tMarks\tGrade")
    print("--------------------------------")
    for i in range(len(students)):
        print(f"{students[i]}\t{marks[i]}\t{grades[i]}")

# MAIN MENU LOOP
while True:
    print("\n---GradeBook Analyzer---")
    print("1) Manual Entry")
    print("2) Load CSV")
    print("3) Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        students, marks = manual_entry()
    elif choice == "2":
        path = input("CSV file path: ")
        students, marks = load_csv(path)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
        continue

    if not students or not marks:
        print("No data available.")
        continue

    # PROCESSING & RESULTS
    print("\n--- RESULTS ---")
    print("Average:", average(marks))
    print("Median:", median(marks))

    hi_name, hi_score = max_score_student(students, marks)
    print("Highest:", hi_name, hi_score)

    lo_name, lo_score = min_score_student(students, marks)
    print("Lowest:", lo_name, lo_score)

    grades = grade_list(marks)
    dist = grade_distribution(grades)
    print("\nGrade Distribution:", dist)

    passed, failed = pass_fail(students, marks)
    print("\nPassed:", passed)
    print("Failed:", failed)

    print_table(students, marks, grades)