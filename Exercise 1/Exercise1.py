import array

# Integers: Seating counts for classroom rows
row_counts = [6, 8, 7, 5, 9]  # Number of seats in each row
total_seats = sum(row_counts)
average_seats = total_seats / len(row_counts)
min_seats = min(row_counts)
max_seats = max(row_counts)

# Strings: Formatted report using f-strings
report = (
    f"Classroom Seating Plan Report\n"
    f"Total Seats: {total_seats}\n"
    f"Average Seats per Row: {average_seats:.2f}\n"
    f"Minimum Seats in a Row: {min_seats}\n"
    f"Maximum Seats in a Row: {max_seats}\n"
)
summary = f"Summary: Total={total_seats}, Average={average_seats:.2f}"

print(report)
print(summary)

# Booleans: Threshold condition & compound boolean
threshold = 7
if average_seats > threshold and max_seats >= 9:
    print("Status: Above Standard")
else:
    print("Status: Below Standard")

# Lists: Maintain and modify student names
student_list = ["Alice", "Bob", "Charlie", "Diana"]
print("Original student list:", student_list)
student_list.append("Eve")  # Add new student
# Remove student whose name starts with 'B'
for student in student_list[:]:
    if student.startswith('B'):
        student_list.remove(student)
print("After addition and removal:", student_list)
student_list.sort()
print("Sorted student list:", student_list)

# Arrays: Fixed-size data using array module
row_counts_array = array.array('i', row_counts)
array_sum = sum(row_counts_array)
print(f"Sum from array: {array_sum}, Sum from list: {total_seats}")

# Dictionaries: List of seat records
seat_records = [
    {"id": 1, "name": "Row 1", "value": 6},
    {"id": 2, "name": "Row 2", "value": 8},
    {"id": 3, "name": "Row 3", "value": 7},
    {"id": 4, "name": "Row 4", "value": 5},
    {"id": 5, "name": "Row 5", "value": 9},
]
# Update record for Row 3
for record in seat_records:
    if record["id"] == 3:
        record["value"] = 8
# Delete record for Row 4
seat_records
