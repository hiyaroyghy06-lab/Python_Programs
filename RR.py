n = int(input("Enter number of processes: "))
quantum = int(input("Enter time quantum: "))

processes = []
for i in range(n):
    at = int(input(f"Arrival time of P{i+1}: "))
    bt = int(input(f"Burst time of P{i+1}: "))
    processes.append([i+1, at, bt])

remaining = [p[2] for p in processes]
time = 0
completed = 0
wt = [0]*n
tat = [0]*n
queue = []

while completed != n:
    for i in range(n):
        if processes[i][1] <= time and remaining[i] > 0:
            if i not in queue:
                queue.append(i)

    if not queue:
        time += 1
        continue

    idx = queue.pop(0)

    if remaining[idx] > quantum:
        time += quantum
        remaining[idx] -= quantum
    else:
        time += remaining[idx]
        remaining[idx] = 0
        completed += 1

        tat[idx] = time - processes[idx][1]
        wt[idx] = tat[idx] - processes[idx][2]

print("\n--- ROUND ROBIN RESULT ---")
print("Average Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)

