"""
Banker's Algorithm - safe state checker.

Need[i][j] = Max[i][j] - Allocation[i][j]
A process can run if its Need <= Work (currently available resources).
When it finishes, it releases its Allocation back into Work.
If every process can finish this way, the system is safe and the order
in which they finished is a safe sequence.

Usage:
    python bankers.py            # enter data through the console
"""
import sys


def read_matrix(name, rows, cols):
    print(f"Enter {name} matrix ({rows} rows, {cols} values each, space-separated):")
    matrix = []
    for i in range(rows):
        while True:
            try:
                row = list(map(int, input(f"  P{i}: ").split()))
                if len(row) == cols and all(v >= 0 for v in row):
                    break
            except ValueError:
                pass
            print(f"  Please enter exactly {cols} non-negative integers.")
        matrix.append(row)
    return matrix


def read_input():
    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resources: "))
    allocation = read_matrix("Allocation", n, m)
    maximum = read_matrix("Maximum", n, m)
    print("Enter Available resources (space-separated):")
    available = list(map(int, input("  ").split()))
    return n, m, allocation, maximum, available


def sample_input():
    """Classic textbook example: 5 processes, 3 resource types (A, B, C)."""
    allocation = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
    maximum    = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
    available  = [3, 3, 2]
    return 5, 3, allocation, maximum, available


def calculate_need(maximum, allocation):
    return [[mx - al for mx, al in zip(max_row, alloc_row)]
            for max_row, alloc_row in zip(maximum, allocation)]


def find_safe_sequence(n, m, need, allocation, available):
    """Return a safe sequence (list of process indexes) or None if unsafe."""
    work = available[:]                 # resources currently free
    finished = [False] * n
    sequence = []

    progress = True
    while progress and len(sequence) < n:
        progress = False
        for i in range(n):
            if not finished[i] and all(need[i][j] <= work[j] for j in range(m)):
                # P_i can finish, so it returns everything it holds
                for j in range(m):
                    work[j] += allocation[i][j]
                finished[i] = True
                sequence.append(i)
                progress = True

    return sequence if len(sequence) == n else None


def main():
    data = sample_input() if "--sample" in sys.argv else read_input()
    n, m, allocation, maximum, available = data

    need = calculate_need(maximum, allocation)

    print("\nNeed Matrix:")
    for i, row in enumerate(need):
        print(f"P{i}: {row}")

    sequence = find_safe_sequence(n, m, need, allocation, available)
    print()
    if sequence:
        print("System is in a Safe State.")
        print("Safe Sequence: " + " → ".join(f"P{i}" for i in sequence))
    else:
        print("System is in an UNSAFE State. No safe sequence exists (possible deadlock).")


if __name__ == "__main__":
    main()
