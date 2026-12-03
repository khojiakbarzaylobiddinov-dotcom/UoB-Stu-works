import datetime
print("Welcome to Mors's Software Ltd")
# Step 1: Collect student details and optional time
student_id = input("Enter Student ID: ")
first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")
time = int(input("enter the time from 0-23"))
# Step 2: Determine the hour and select the appropriate greeting
if time == "":
    # Extra feature: automatically fetch the system hour if skipped
    hour = datetime.datetime.now().hour
else:
    hour = int(time)
if 5 <= hour < 12:
    greeting = "morning"
elif 12 <= hour < 18:
    greeting = "afternoon"
else:
    greeting = "evening"

print("\nGood " + greeting + ", " + first_name + " " + last_name + "!")
print("Student ID: " + student_id)

# Step 3: Input four test marks with basic range validation (0-100)
mark1 = float(input("\nEnter Test Mark 1 (0-100): "))
while mark1 < 0 or mark1 > 100:
    mark1 = float(input("Invalid mark. Enter Test Mark 1 (0-100): "))

mark2 = float(input("Enter Test Mark 2 (0-100): "))
while mark2 < 0 or mark2 > 100:
    mark2 = float(input("Invalid mark. Enter Test Mark 2 (0-100): "))

mark3 = float(input("Enter Test Mark 3 (0-100): "))
while mark3 < 0 or mark3 > 100:
    mark3 = float(input("Invalid mark. Enter Test Mark 3 (0-100): "))

mark4 = float(input("Enter Test Mark 4 (0-100): "))
while mark4 < 0 or mark4 > 100:
    mark4 = float(input("Invalid mark. Enter Test Mark 4 (0-100): "))

# Step 4: Calculate and display the average mark
average = (mark1 + mark2 + mark3 + mark4) / 4
print("\nAverage Mark: " + str(round(average, 2)))

# Step 5: Find highest and lowest marks using conditional statements only
highest = mark1
lowest = mark1

if mark2 > highest:
    highest = mark2
if mark2 < lowest:
    lowest = mark2

if mark3 > highest:
    highest = mark3
if mark3 < lowest:
    lowest = mark3

if mark4 > highest:
    highest = mark4
if mark4 < lowest:
    lowest = mark4

print("Highest Mark: " + str(highest))
print("Lowest Mark: " + str(lowest))

# Step 6: Calculate and display the difference between highest and lowest
difference = highest - lowest
print("Difference between highest and lowest: " + str(difference))

# Step 7: Evaluate pass/fail status and performance feedback
if average >= 60:
    print("Status: Pass")
    if average >= 80:
        print("Excellent.")
    elif average >= 70:
        print("Well done.")
else:
    print("Status: Fail")
