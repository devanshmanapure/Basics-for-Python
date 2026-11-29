#factorial of n numbers using for
n = int(input("Enter a nnumber n: "))
factorial = 1
for i in range(1,n+1):
  factorial = factorial*i
print("factorial is: ", factorial)