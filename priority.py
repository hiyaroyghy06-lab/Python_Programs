n = int(input("Enter number of processes: "))

processes = []
burst_time = []
priority = []

for i in range(n):
    bt = int(input(f"Enter Burst Time for Process P{i+1}: "))
    pr = int(input(f"Enter Priority for Process P{i+1} (lower number = higher priority): "))
    burst_time.append(bt)
    priority.append(pr)
    processes.append(f"P{i+1}")

for i in range(n):
    for j in range(i + 1, n):
        if priority[i] > priority[j]:
            priority[i], priority[j] = priority[j], priority[i]
            burst_time[i], burst_time[j] = burst_time[j], burst_time[i]
            processes[i], processes[j] = processes[j], processes[i]

waiting_time = [0] * n
turnaround_time = [0] * n

for i in range(1, n):
    waiting_time[i] = waiting_time[i - 1] + burst_time[i - 1]

for i in range(n):
    turnaround_time[i] = waiting_time[i] + burst_time[i]

avg_wt = sum(waiting_time) / n
avg_tat = sum(turnaround_time) / n

print("\nProcess\tPriority\tBurst Time\tWaiting Time\tTurnaround Time")
for i in range(n):
    print(f"{processes[i]}\t{priority[i]}\t\t{burst_time[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")
