#Duplicate Digit Counter
num = int(input("Enter a number: "))
digit = int(input("Enter digit to find: "))
count = 0
while num > 0:
    last_digit = num % 10
    if last_digit == digit:
        count += 1
    num = num // 10
print(f"Digit {digit} appears {count} times.")