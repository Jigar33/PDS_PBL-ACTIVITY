# Variables and dynamic typing

name = "Jigar"          # string
age = 18                # int
marks = 85.5            # float
passed = True            # boolean

# Type Conversion

int_marks = int(marks)
str_age = str(age)

print(f"Original Marks (float): {marks}, \nConverted (int): {int_marks}")
print("Age as string: " + str_age)
print(type(passed))