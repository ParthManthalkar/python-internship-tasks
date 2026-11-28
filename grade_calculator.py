# Task 3: Student marks, total, percentage and grade
subjects = 5
marks = []
for i in range(1, subjects + 1):
    m = float(input(f"Enter marks for subject {i} (out of 100): "))
    marks.append(m)

total = sum(marks)
percentage = total / subjects

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Total marks:", total, "out of", subjects * 100)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
