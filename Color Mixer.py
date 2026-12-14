#Color Mixer
colors = {
    ("red", "blue"): "Purple",
    ("red", "yellow"): "Orange",
    ("blue", "yellow"): "Green",
    ("red", "white"): "Pink",
    ("blue", "white"): "Sky Blue",
    ("black", "white"): "Grey"
}
print("Available colours: Red, Blue, Yellow, White, Black")
c1 = input("Enter first colour: ").lower()
c2 = input("Enter second colour: ").lower()
if (c1, c2) in colors:
    print("Mixed colour:", colors[(c1, c2)])
elif (c2, c1) in colors:
    print("Mixed colour:", colors[(c2, c1)])
else:
    print("Invalid combination!")