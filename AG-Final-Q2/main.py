size = int(input("Enter grid size (1-8): "))

while size < 1 or size > 8:
    size = int(input("Enter a size between 1 and 8: "))

print("1 = Top Left")
print("2 = Top Right")
print("3 = Bottom Left")
print("4 = Bottom Right")

corner = int(input("Choose starting corner (1-4): "))

while corner not in (1, 2, 3, 4):
    corner = int(input("Choose 1-4: "))

stop = int(input("Enter stopping number: "))

grid = [[0] * size for _ in range(size)]

for row in range(size):
    for col in range(size):
        if corner == 1:
            number = row + col + 1
        elif corner == 2:
            number = row + (size - 1 - col) + 1
        elif corner == 3:
            number = (size - 1 - row) + col + 1
        else:
            number = (size - 1 - row) + (size - 1 - col) + 1

        if number <= stop:
            grid[row][col] = number

print("\nResult:")

for row in grid:
    print(" ".join(f"{number:2}" for number in row))

