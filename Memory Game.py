#Memory Game
sequence = [4, 8, 2, 9, 5]
user = input("Enter 5 numbers: ").split()
correct = 0
for i in range(5):
    if int(user[i]) == sequence[4-i]:
        correct += 1
print("Correct positions:", correct)
if correct == 5:
    print("Perfect Memory!")