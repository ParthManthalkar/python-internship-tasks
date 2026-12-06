# Task 2: Analyse the marks of 10 students stored in two parallel lists

names = ["Aarav", "Diya", "Rohan", "Sneha", "Karan",
         "Meera", "Vikram", "Anjali", "Rahul", "Priya"]
marks = [78, 92, 65, 88, 45, 73, 92, 58, 81, 69]

# Step 1: highest and lowest marks
highest = max(marks)
lowest = min(marks)

# Step 2: class average = sum of marks / number of students
average = sum(marks) / len(marks)

# Step 3: count students scoring above the average
above_average = 0
for m in marks:
    if m > average:
        above_average += 1

print("Student     Marks")
print("-" * 18)
for i in range(len(names)):
    print(f"{names[i]:<10} {marks[i]:>5}")
print("-" * 18)

# names[i] and marks[i] belong to the same student (same index),
# so we search the marks list and read the name at that index.
# Checking every index also handles ties (two students with the same mark).
for i in range(len(marks)):
    if marks[i] == highest:
        print(f"Topper         : {names[i]} ({highest})")
for i in range(len(marks)):
    if marks[i] == lowest:
        print(f"Lowest scorer  : {names[i]} ({lowest})")

print(f"Class average  : {average:.2f}")
print(f"Above average  : {above_average} students")
