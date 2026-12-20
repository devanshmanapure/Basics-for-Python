#Hospital Priority Queue Management System
patients = {
    "Rahul": "Low",
    "Aman": "Critical",
    "Sneha": "Medium",
    "Riya": "Critical",
    "Karan": "Low"
}
priority = {"Critical": 1, "Medium": 2, "Low": 3}
name = input("Enter patient name: ")
condition = input("Enter condition: ").capitalize()
if condition in priority:
    patients[name] = condition
    queue = sorted(patients, key=lambda x: priority[patients[x]])
    print("\nUpdated treatment queue:")
    for i in queue:
        print(i, "-", patients[i])
else:
    print("Invalid condition!")