def add_student():
    name = input("Enter Student name: ")
    return name

def get_marks():
    marks = []

    for i in range(5):
        mark = int(input(f"Enter subject {i+1} marks: "))
        marks.append(mark)

    return marks

def calculate_percentage(marks):
    total = sum(marks)
    percentage = total/5

    return total, percentage

def calculate_grade(percentage):
    if percentage>=90 and percentage<100:
        grade = "A"

    elif percentage>=80:
        grade = "B"

    elif percentage>=70:
        grade = "C"

    elif percentage>=40:
        grade = "D"

    else:
        grade = "F"

    return grade


def generate_report(name, marks, total, percentage, grade):

    report = f"""
==== Report card ====

Student name: {name}
Marks: {marks}
Total obtained marks: {total}
Percentage: {round(percentage, 2)}%
Grade: {grade}
Status: {"Pass" if percentage>=40 else "FAIL"}
"""
    
    return report


def save_report(report):
    with open("data/report_cards.txt", "a") as file:
        file.write(report)
        file.write("\n")

def save_student(name):
    with open("data/students.txt", "a") as file:
        file.write(name)
        file.write("\n")


def main():
    print("==== School Result Generator ====")

    name = add_student()
    marks = get_marks()
    total, percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    report = generate_report(name, marks, total, percentage, grade)
    print(report)

    save_student(name)
    save_report(report)

    print("Report saved successfully....")


main()