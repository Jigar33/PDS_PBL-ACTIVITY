# Boolean expressions and control flow

age = 20
marks = 75

is_eligible = (age >= 18) and (marks >= 40)
print(f"Eligible: {is_eligible}")

if marks < 40:
    print("Student has failed.")
elif marks <= 70:
    print("Student has passed.")
else:
    print("Student has scored good marks.")