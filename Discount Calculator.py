#Discount Calculator
cart = {
    "Shoes": 2,
    "Shirts": 4,
    "Watches": 1,
    "Bags": 3
}
for item in cart:
    qty = cart[item]
    if qty >= 3:
        discount = "20%"
    elif qty == 2:
        discount = "10%"
    else:
        discount = "No discount"
    print(item, ":", discount)