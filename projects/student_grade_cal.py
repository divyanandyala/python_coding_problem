#student

def calculate_grade(marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Total Marks:", total)
    print("Average:", average)
    print("Grade:", grade)


marks = []

for i in range(5):
    mark = int(input("Enter subject marks: "))
    marks.append(mark)

calculate_grade(marks)
