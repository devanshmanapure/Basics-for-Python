#Duplicate Username Detector
users = ["alex", "john", "sam", "alex", "mia", "john"]
duplicates = []
for name in users:
    if users.count(name) > 1 and name not in duplicates:
        duplicates.append(name)
print("Duplicate usernames:", ", ".join(duplicates))
print("Total duplicates:", len(duplicates))