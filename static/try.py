import matplotlib.pyplot as plt

# ---------------------------
# Helper function: Gantt Chart
# ---------------------------
def draw_gantt_chart(timeline, title):
    start_times = [t[1] for t in timeline]
    durations = [t[2] - t[1] for t in timeline]
    labels = [t[0] for t in timeline]

    fig, ax = plt.subplots()
    for i, task in enumerate(timeline):
        ax.broken_barh([(task[1], task[2] - task[1])], (10, 9))
        ax.text(task[1] + (task[2] - task[1]) / 3, 12, task[0])

    ax.set_xlabel("Time")
    ax.set_ylabel("Process")
    ax.set_title(title)
    plt.show()


# -------------------------------------
# 1️⃣ FCFS – First Come First Serve
# -------------------------------------
def fcfs(processes):
    processes.sort(key=lambda x: x[1])  # sort by arrival time
    time = 0
    timeline = []
    waiting = []
    turnaround = []

    for p in processes:
        if time < p[1]:
            time = p[1]

        start = time
        finish = start + p[2]

        waiting.append(start - p[1])
        turnaround.append(finish - p[1])

        timeline.append((p[0], start, finish))
        time = finish

    return timeline, waiting, turnaround


# -------------------------------------
# 2️⃣ SJF – Shortest Job First (Non-Preemptive)
# -------------------------------------
def sjf(processes):
    processes2 = processes.copy()
    completed = []
    time = 0
    timeline = []

    while processes2:
        available = [p for p in processes2 if p[1] <= time]

        if available:
            p = min(available, key=lambda x: x[2])
            processes2.remove(p)
            start = time
            finish = start + p[2]

            timeline.append((p[0], start, finish))
            completed.append([p[0], p[1], start - p[1], finish - p[1]])
            time += p[2]
        else:
            time += 1

    waiting = [c[2] for c in completed]
    turnaround = [c[3] for c in completed]
    return timeline, waiting, turnaround


# -------------------------------------
# 3️⃣ Round Robin
# -------------------------------------
def round_robin(processes, quantum=2):
    queue = []
    time = 0
    timeline = []
    remaining = {p[0]: p[2] for p in processes}
    arrival = {p[0]: p[1] for p in processes}

    processes.sort(key=lambda x: x[1])
    i = 0

    while i < len(processes) or queue:
        while i < len(processes) and processes[i][1] <= time:
            queue.append(processes[i][0])
            i += 1

        if not queue:
            time += 1
            continue

        current = queue.pop(0)
        start = time
        run = min(quantum, remaining[current])
        time += run
        remaining[current] -= run
        timeline.append((current, start, time))

        for p in processes:
            if p[0] != current and p[1] <= time and p[0] not in queue and remaining[p[0]] > 0:
                queue.append(p[0])

    # Calculate waiting & turnaround
    waiting = []
    turnaround = []

    for p in processes:
        finish = max([t[2] for t in timeline if t[0] == p[0]])
        tat = finish - p[1]
        wt = tat - p[2]
        waiting.append(wt)
        turnaround.append(tat)

    return timeline, waiting, turnaround


# -------------------------------------
# 4️⃣ Priority Scheduling (Non-Preemptive)
# -------------------------------------
def priority_scheduling(processes):
    processes2 = processes.copy()
    time = 0
    timeline = []
    completed = []

    while processes2:
        available = [p for p in processes2 if p[1] <= time]
        if available:
            p = min(available, key=lambda x: x[3])  # priority
            processes2.remove(p)
            start = time
            finish = start + p[2]

            timeline.append((p[0], start, finish))
            completed.append([p[0], p[1], start - p[1], finish - p[1]])
            time += p[2]
        else:
            time += 1

    waiting = [c[2] for c in completed]
    turnaround = [c[3] for c in completed]
    return timeline, waiting, turnaround


# -------------------------------
# 🔥 MAIN PROGRAM
# -------------------------------
print("\nPROCESS SCHEDULER SIMULATION (FCFS, SJF, RR, PRIORITY)\n")

n = int(input("Enter number of processes: "))

processes = []
print("\nEnter: ProcessName ArrivalTime BurstTime Priority")
for i in range(n):
    p, at, bt, pr = input(f"P{i+1}: ").split()
    processes.append([p, int(at), int(bt), int(pr)])

print("\n1. FCFS\n2. SJF\n3. Round Robin\n4. Priority Scheduling")
ch = int(input("\nSelect Algorithm: "))

if ch == 1:
    timeline, wt, tat = fcfs(processes)
    algo = "FCFS"
elif ch == 2:
    timeline, wt, tat = sjf(processes)
    algo = "SJF"
elif ch == 3:
    q = int(input("Enter Time Quantum: "))
    timeline, wt, tat = round_robin(processes, q)
    algo = "Round Robin"
else:
    timeline, wt, tat = priority_scheduling(processes)
    algo = "Priority Scheduling"

print("\n--- RESULT TABLE ---")
print("Process\tWaiting\tTurnaround")
for i in range(n):
    print(f"{processes[i][0]}\t{wt[i]}\t{tat[i]}")

print("\nAverage Waiting Time:", sum(wt) / n)
print("Average Turnaround Time:", sum(tat) / n)

draw_gantt_chart(timeline, algo + " - Gantt Chart")
