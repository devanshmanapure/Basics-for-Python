# Airport Runway Scheduler
times = list(map(int, input("Enter landing times: ").split(",")))
unsafe = 0
for i in range(1, len(times)):
    gap = times[i] - times[i-1]
    if gap < 10:
        unsafe += 1
print("Earliest landing:", min(times))
print("Unsafe gaps:", unsafe)
if unsafe > 0:
    print("RUNWAY ALERT!")