#Feul Management System
missions = {"Moon": 40, "Mars": 80, "Jupiter": 120, "Saturn": 100}
fuel = 150

while fuel > 0:
    choice = input("Choose mission or exit: ").capitalize()

    if choice == "Exit":
        break
    elif choice in missions and fuel >= missions[choice]:
        fuel -= missions[choice]
        print("Mission started! Remaining fuel:", fuel)
    else:
        print("Invalid mission or insufficient fuel!")

print("Mission ended!")