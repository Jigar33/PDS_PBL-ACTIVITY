import csv

# Writing to a text file
with open("patient_notes.txt", "w") as file:
    file.write(
        "Patient is ready for discharge.\n"
        "Follow-up appointment in 2 weeks."
    )

# Reading from a text file
with open("patient_notes.txt", "r") as file:
    notes = file.read()

print("Patient Notes:")
print(notes)

# Writing data to a CSV file
data = [
    ["Patient ID", "Name", "Status"],
    ["P-101", "John Doe", "Stable"],
    ["P-102", "Jane Smith", "Under Observation"]
]

with open("patients.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)


# Reading data from a CSV file
with open("patients.csv", "r") as csvfile:
    reader = csv.reader(csvfile)

    print("\nCSV File Contents:")

    for row in reader:
        print(row)