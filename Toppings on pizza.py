#Toppings on pizza
toppings = ["pepperoni", "mushrooms", "green peppers", "extra cheese"]
print("Available toppings:")
for topping in toppings:
    print(topping)
pizza = []
for i in range(3):
    topping = input("Enter a topping to add to your pizza: ")
    if topping in toppings:
        pizza.append(topping)
        print(f"{topping} added to your pizza.")
    else:
        print(f"Sorry, we don't have {topping}.")