# CPU Scheduling & Banker's Algorithm

Operating Systems activity: simulation of CPU scheduling algorithms and the
Banker's Algorithm for deadlock avoidance.

**Source Code Link:** https://github.com/mishgellica/CS19_LabExam2.git 
*(Source files `scheduling.py` and `bankers.py` are also included directly in this archive.)*

## Requirements
- Python 3.8 or newer (no external libraries needed)

## Files
| File | Description |
|------|-------------|
| `scheduling.py` | FCFS (non-preemptive), SJF (non-preemptive), Round Robin (preemptive) |
| `bankers.py` | Banker's Algorithm safe-state checker |
| `sample.txt` | Sample run of both programs |

## How to run

### 1. CPU Scheduling
```
python scheduling.py
```
Enter, when prompted: number of processes, the arrival and burst time of each
process, and the time quantum (used by Round Robin). The program runs all three
algorithms on the same input and prints, for each one:
- Gantt chart
- Per-process completion, turnaround and waiting times
- Average Waiting Time and Average Turnaround Time

(`IDLE` appears in the Gantt chart if the CPU waits for the next arrival.)

### 2. Banker's Algorithm
```
python bankers.py
```
Enter the number of processes, number of resources, the Allocation matrix,
the Maximum matrix, and the Available resources (one row per line, values
separated by spaces).

To run the built-in example without typing anything:
```
python bankers.py --sample
```
Output: the Need matrix, whether the system is in a Safe or Unsafe state, and
the safe sequence (if one exists).

## Formulas used
- Turnaround Time = Completion Time - Arrival Time
- Waiting Time = Turnaround Time - Burst Time
- Need = Maximum - Allocation
