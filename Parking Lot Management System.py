#Parking Lot Management System
entered = int(input("Vehicles entering: "))
left = int(input("Vehicles leaving: "))

parked = entered - left
available = 20 - parked

print("Vehicles parked:", parked)
print("Available spaces:", available)