#USD to INR converter using functions
def converter(usd_value):
  inr_value = usd_value * 92.98
  print("Today's rate:", usd_value, "USD =", inr_value, "INR")
n = int(input("Enter a value: "))
converter(n)