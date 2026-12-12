# Lost Item Finder
items = ["phone", "keys", "wallet", "watch", "bag",
         "laptop", "charger", "bottle"]
x = input("Enter item to find: ").lower()
found = False
for i in range(len(items)):
    if items[i] == x:
        print("Item found!")
        print("Position:", i + 1)
        found = True
if found == False:
    print("Item Not Found!")
print("Total items:", len(items))