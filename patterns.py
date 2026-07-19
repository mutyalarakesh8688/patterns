# Program: Print a Number Triangle Pattern using Nested Loops
# This program accepts a positive integer from the user and
# prints a number triangle pattern using nested loops.
# It also handles invalid and negative inputs.

def print_pattern(size):
    for i in range(1, size + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

try:
    n = int(input("Enter the size of the pattern: "))

    if n <= 0:
        print("Error: Please enter a positive integer greater than 0.")
    else:
        print("\nNumber Pattern:")
        print_pattern(n)

except ValueError:
    print("Error: Invalid input! Please enter a valid integer.")
