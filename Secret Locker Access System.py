#Secret Locker Access System
lockers = {
    "A12": "4821",
    "B15": "7392",
    "C20": "1568"
}
locker = input("Enter locker ID: ")
if locker in lockers:
    for i in range(3):
        code = input("Enter access code: ")
        if code == lockers[locker]:
            print("Locker Unlocked!")
            break
        else:
            print("Wrong access code!")
    else:
        print("Access denied!")
else:
    print("Locker not found!")