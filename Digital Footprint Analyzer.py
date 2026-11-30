# Digital Footprint Analyzer
visits = [12, 45, 8, 67, 23, 90, 15]
print("Longest visit:", max(visits))
print("Shortest visit:", min(visits))
count = 0
total = 0
for i in visits:
    total += i
    if i > 30:
        count += 1
print("Long visits:", count)
print("Average duration:", round(total/len(visits), 2))