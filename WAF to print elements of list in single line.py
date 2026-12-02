#WAF to print elements of list in single line
gadgets = ["laptop", "phone", "headphones", "mic", "watch"]

def items_list(list):
  for items in list:
    print(items, end=" ")

items_list(gadgets)