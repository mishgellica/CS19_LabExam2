"""
CPU Scheduling Simulator
Algorithms:
  1. FCFS (First Come First Serve)       - non-preemptive
  2. SJF  (Shortest Job First)           - non-preemptive
  3. Round Robin                         - preemptive (uses a time quantum)

Each algorithm returns a Gantt chart as a list of (label, start, end) segments
and fills in each process's completion time (ct). Waiting/turnaround times are
then computed the same way for every algorithm:
    turnaround = completion - arrival
    waiting    = turnaround - burst
"""
from collections import deque


# ---------- input ----------
def read_int(prompt, minimum=0):
    """Keep asking until the user types an integer >= minimum."""
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"  Please enter a whole number >= {minimum}.")


def read_processes():
    n = read_int("Enter number of processes: ", 1)
    procs = []
    for i in range(1, n + 1):
        at = read_int(f"  Arrival time of P{i}: ", 0)
        bt = read_int(f"  Burst time of P{i}: ", 1)
        procs.append({"pid": f"P{i}", "at": at, "bt": bt, "ct": 0})
    return procs


# ---------- helpers ----------
def add_segment(gantt, label, start, end):
    """Append a Gantt segment; merge with the previous one if same label."""
    if gantt and gantt[-1][0] == label and gantt[-1][2] == start:
        gantt[-1] = (label, gantt[-1][1], end)
    else:
        gantt.append((label, start, end))


# ---------- algorithms ----------
def fcfs(procs):
    """Non-preemptive: run processes in order of arrival."""
    gantt, time = [], 0
    for p in sorted(procs, key=lambda p: p["at"]):
        if time < p["at"]:                      # CPU idle until process arrives
            add_segment(gantt, "IDLE", time, p["at"])
            time = p["at"]
        add_segment(gantt, p["pid"], time, time + p["bt"])
        time += p["bt"]
        p["ct"] = time
    return gantt


def sjf(procs):
    """Non-preemptive: among arrived processes, run the shortest burst first."""
    gantt, time = [], 0
    pending = list(procs)
    while pending:
        ready = [p for p in pending if p["at"] <= time]
        if not ready:                           # nothing has arrived yet
            nxt = min(p["at"] for p in pending)
            add_segment(gantt, "IDLE", time, nxt)
            time = nxt
            continue
        p = min(ready, key=lambda p: (p["bt"], p["at"]))   # ties -> earlier arrival
        add_segment(gantt, p["pid"], time, time + p["bt"])
        time += p["bt"]
        p["ct"] = time
        pending.remove(p)
    return gantt


def round_robin(procs, quantum):
    """Preemptive: each process runs at most `quantum` units, then goes to the back."""
    gantt, time = [], 0
    order = sorted(procs, key=lambda p: p["at"])
    remaining = {p["pid"]: p["bt"] for p in procs}
    queue, i, done = deque(), 0, 0

    def admit():
        """Move every process that has arrived by `time` into the ready queue."""
        nonlocal i
        while i < len(order) and order[i]["at"] <= time:
            queue.append(order[i])
            i += 1

    while done < len(order):
        admit()
        if not queue:                           # CPU idle until next arrival
            add_segment(gantt, "IDLE", time, order[i]["at"])
            time = order[i]["at"]
            continue
        p = queue.popleft()
        run = min(quantum, remaining[p["pid"]])
        add_segment(gantt, p["pid"], time, time + run)
        time += run
        remaining[p["pid"]] -= run
        admit()                                 # arrivals during the slice queue BEFORE the preempted process
        if remaining[p["pid"]] > 0:
            queue.append(p)
        else:
            p["ct"] = time
            done += 1
    return gantt


# ---------- output ----------
def print_gantt(gantt):
    bar, times = "|", str(gantt[0][1])
    for label, _, end in gantt:
        width = max(len(label), len(str(end))) + 2
        bar += label.center(width) + "|"
        times = times.ljust(len(bar) - 1) + str(end)
    print("\nGantt Chart:")
    print(bar)
    print(times)


def print_results(procs, gantt):
    print_gantt(gantt)
    print(f"\n{'Process':<9}{'Arrival':<9}{'Burst':<8}{'Completion':<12}{'Turnaround':<12}{'Waiting':<8}")
    total_wt = total_tat = 0
    for p in procs:
        tat = p["ct"] - p["at"]
        wt = tat - p["bt"]
        total_wt += wt
        total_tat += tat
        print(f"{p['pid']:<9}{p['at']:<9}{p['bt']:<8}{p['ct']:<12}{tat:<12}{wt:<8}")
    n = len(procs)
    print(f"\nAverage Waiting Time    : {total_wt / n:.2f}")
    print(f"Average Turnaround Time : {total_tat / n:.2f}")


def run(name, algo, procs, *args):
    """Run one algorithm on a fresh copy of the processes and print everything."""
    copy = [dict(p) for p in procs]
    print(f"\n{'=' * 8} {name} {'=' * 8}")
    print_results(copy, algo(copy, *args))


# ---------- main ----------
def main():
    print("=== CPU Scheduling Simulator ===")
    procs = read_processes()

    print("\nChoose an algorithm:")
    print("  1. FCFS (Non-Preemptive)")
    print("  2. SJF (Non-Preemptive)")
    print("  3. Round Robin (Preemptive)")
    print("  4. Run All")
    choice = read_int("Enter choice (1-4): ", 1)
    while choice > 4:
        print("  Please enter a number from 1 to 4.")
        choice = read_int("Enter choice (1-4): ", 1)

    quantum = None
    if choice in (3, 4):
        quantum = read_int("Enter time quantum (for Round Robin): ", 1)

    if choice in (1, 4):
        run("FCFS (Non-Preemptive)", fcfs, procs)
    if choice in (2, 4):
        run("SJF (Non-Preemptive)", sjf, procs)
    if choice in (3, 4):
        run(f"Round Robin (Preemptive, q={quantum})", round_robin, procs, quantum)

if __name__ == "__main__":
    main()
