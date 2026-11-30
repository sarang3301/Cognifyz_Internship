print("Number Pyramid Generator")

while True:
    try:
        rows = int(input("Enter number of rows (1-9): "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if 1 <= rows <= 9:
        break
    print("Rows must be between 1 and 9.")

for row in range(1, rows + 1):
    print(" " * (rows - row), end="")   # leading spaces

    for num in range(1, row + 1):       # count up
        print(num, end="")

    for num in range(row - 1, 0, -1):   # count down
        print(num, end="")

    print()                             # move to next line