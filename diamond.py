rowSize = int(input("Enter the number of rows: "))
if rowSize % 2 == 0:
    halfDiamRow = rowSize // 2
else:
    halfDiamRow = (rowSize // 2) + 1

# Upper half including middle
for i in range(1, halfDiamRow + 1):
    space = halfDiamRow - i
    for j in range(space):
        print(" ", end="")
    num = 1
    for j in range(2*i - 1):
        print(num % 10, end="")
        num += 1
    print()

# Lower half
for i in range(halfDiamRow - 1, 0, -1):
    space = halfDiamRow - i
    for j in range(space):
        print(" ", end="")
    num = 1
    for j in range(2*i - 1):
        print(num % 10, end="")
        num += 1
    print()