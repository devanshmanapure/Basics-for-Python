#Attendance Tracker
attendance = [1, 1, 0, 1, 0, 0, 1, 1, 1, 0]

present = attendance.count(1)
absent = attendance.count(0)

print("Attendance:", present * 10, "%")
print("Total absences:", absent)

if absent >= 3:
    print("Status: Warning")
else:
    print("Status: Good")