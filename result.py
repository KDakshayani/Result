import sys

def calculate_total(marks):
    return sum(marks)

def calculate_percentage(marks):
    return sum(marks) / 5

def check_result(marks):
    for mark in marks:
        if mark < 35:
            return "Fail"
    return "Pass"

if __name__ == "__main__":
    name = sys.argv[1]
    marks = list(map(int, sys.argv[2:7]))

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    result = check_result(marks)

    print("Student Name:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage)
    print("Result:", result)
