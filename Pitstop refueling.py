#Pitstop refueling
cars = {
    "Car 1": 15,
    "Car 2": 80,
    "Car 3": 25,
    "Car 4": 10,
    "Car 5": 60
}
for car in cars:
    if cars[car] < 30:
        print("Pit stop:", car)
        cars[car] += 50
print("\nUpdated fuel:")
for car in cars:
    print(car, ":", cars[car], "%")