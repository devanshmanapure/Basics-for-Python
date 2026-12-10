#Mini Airport Baggage Scanner
weights = []
for i in range(5):
    w = int(input("Enter bag weight: "))
    weights.append(w)
overweight = 0
for w in weights:
    if w > 20:
        overweight += 1
print("Overweight bags:", overweight)
print("Heaviest bag:", max(weights), "kg")
print("Total weight:", sum(weights), "kg")