#Recursive function to print all elements in a list using indexing
def print_list(list, idx=0): #optional parameter for index
  if(idx == len(list)):
    return
    
  print(list[idx])
  print_list(list, idx+1)
    
fruits = ["mango", "apple", "grapes", "banana", "orange"]
print_list(fruits)