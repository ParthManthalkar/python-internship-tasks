# Task 1: Multiplication table of any number using a for loop

while True:
    try:
        number = int(input("Enter a number: "))
        break                      # valid integer -> leave the retry loop
    except ValueError:
        print("Invalid input. Please enter a whole number.")

print(f"\nMultiplication table of {number}")
print("-" * 24)
for i in range(1, 11):             # i takes the values 1, 2, ..., 10
    print(f"{number} x {i:2} = {number * i}")
