#Bidder Auction Program
bids = {
    "Rahul": 500,
    "Sneha": 750,
    "Aman": 650,
    "Riya": 900
}
while True:
    name = input("Enter name: ")
    amount = int(input("Enter bid: "))
    bids[name] = amount
    choice = input("Add another bid? (yes/no): ").lower()
    if choice == "no":
        break
winner = max(bids, key=bids.get)
print("\nAuction winner:", winner)
print("Winning bid:", bids[winner])