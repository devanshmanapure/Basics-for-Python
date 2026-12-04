#Recursive function
def show(n):
  if(n == 0):
    return
  print(n)
  show(n-1)
a = int(input("Enter a number: "))
show(a)