# Loops and loop control
numbers = [1, 2, 3, 4, 5]

# For loop with continue
for num in numbers:
    if num == 3:
        continue
    print("Number:", num)

# While loop
count = 1
while count <= 3:
    print("Count:", count)
    count += 1

# Nested loop
for i in range(1, 3):
    for j in range(1, 3):
        print("Pair:", i, j)

# Break
for num in numbers:
    if num == 4:
        break
    print("Before break:", num)

# Pass
for num in numbers:
    if num == 3:
        pass
    print("Pass example:", num)