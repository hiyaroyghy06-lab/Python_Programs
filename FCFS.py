# FCFS Scheduling Algorithm (Beginner Friendly - No lambda function)

n = int(input("Enter number of processes: "))

processes = []
burst_time = []
arrival_time = []

# Taking user input
for i in range(n):
    print(f"\nProcess P{i+1}:")
    bt = int(input("Enter Burst Time: "))
    at = int(input("Enter Arrival Time: "))
    
    processes.append(f"P{i+1}")
    burst_time.append(bt)
    arrival_time.append(at)

# -------------------------------
# Manual Bubble Sort by Arrival Time (No lambda function)
# -------------------------------

for i in range(n):
    for j in range(0, n - i - 1):
        if arrival_time[j] > arrival_time[j + 1]:
            # Swap arrival time
            arrival_time[j], arrival_time[j + 1] = arrival_time[j + 1], arrival_time[j]
            
            # Swap burst time
            burst_time[j], burst_time[j + 1] = burst_time[j + 1], burst_time[j]
            
            # Swap process names
            processes[j], processes[j + 1] = processes[j + 1], processes[j]

# Arrays for calculation
waiting_time = [0] * n
turnaround_time = [0] * n
completion_time = [0] * n

# FCFS Calculation
completion_time[0] = arrival_time[0] + burst_time[0]
turnaround_time[0] = completion_time[0] - arrival_time[0]
waiting_time[0] = turnaround_time[0] - burst_time[0]

for i in range(1, n):
    # CPU waits if process arrives later than completion time
    completion_time[i] = max(completion_time[i-1], arrival_time[i]) + burst_time[i]

    turnaround_time[i] = completion_time[i] - arrival_time[i]
    waiting_time[i] = turnaround_time[i] - burst_time[i]

# Averages
avg_wt = sum(waiting_time) / n
avg_tat = sum(turnaround_time) / n

# Output
print("\nProcess\tAT\tBT\tWT\tTAT")
for i in range(n):
    print(f"{processes[i]}\t{arrival_time[i]}\t{burst_time[i]}\t{waiting_time[i]}\t{turnaround_time[i]}")

print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")
