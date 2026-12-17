#Room Booking System
rooms = {
    101: "Occupied",
    102: "Available",
    103: "Occupied",
    104: "Available",
    105: "Available"
}
room = int(input("Enter room number: "))
if room in rooms:
    if rooms[room] == "Available":
        rooms[room] = "Occupied"
        print("Room booked successfully!")
    else:
        print("Room already booked!")
else:
    print("Invalid room number!")
print("Updated rooms:", rooms)