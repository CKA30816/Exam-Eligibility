# Exam Eligibility Program

# Taking user input
total_working_days = int(input("Enter total number of working days: "))
days_absent = int(input("Enter total number of days absent: "))

# Calculating days present
days_present = total_working_days - days_absent

# Calculating attendance percentage
attendance_percentage = (days_present / total_working_days) * 100

# Display attendance percentage
print("Attendance Percentage:", attendance_percentage, "%")

# Checking exam eligibility
if attendance_percentage >= 75:
    print("You are eligible to sit in the exam.")
else:
    print("You are NOT eligible to sit in the exam.")
