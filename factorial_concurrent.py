"""
factorial_concurrent.py
-----------------------
Q3: Concurrent processing in Python.

  * factorial(n)          : iterative factorial; Big-O derived in the report.
  * run_with_threads()    : computes 50!, 100!, 200! in 3 separate threads
                            and measures T = (last end) - (first start) in ns.
  * run_sequentially()    : same three factorials, no threading.
  * Both are repeated for 10 rounds; per-round T and the average are printed.

Timing uses time.perf_counter_ns() -> nanosecond resolution.
"""

import threading
import time

ROUNDS = 10
NUMBERS = [50, 100, 200]


# --------------------------------------------------------------------------- #
#  The function whose Big-O we analyse in the report
# --------------------------------------------------------------------------- #
def factorial(n):
    """Iterative factorial: n! = 1 x 2 x 3 x ... x n."""
    result = 1                 # 1 operation
    for i in range(2, n + 1):  # loop runs (n - 1) times
        result *= i            # 1 multiply per iteration  -> O(n) total
    return result              # 1 operation
    # Primitive ops ~ 1 + (n-1) + 1 = n + 1  ->  Big-O = O(n)


# --------------------------------------------------------------------------- #
#  Worker used by each thread. Records start/end time of THIS thread.
# --------------------------------------------------------------------------- #
def _worker(n, timings, idx):
    start = time.perf_counter_ns()
    factorial(n)                       # actual work
    end = time.perf_counter_ns()
    timings[idx] = (start, end)        # store this thread's start & end


# --------------------------------------------------------------------------- #
#  MULTITHREADED run  (3 threads, 1 per number)
# --------------------------------------------------------------------------- #
def run_with_threads(numbers=NUMBERS):
    timings = [None] * len(numbers)
    threads = []

    # Create and start one thread per factorial.
    for idx, n in enumerate(numbers):
        t = threading.Thread(target=_worker, args=(n, timings, idx))
        threads.append(t)
        t.start()

    # Wait for every thread to finish.
    for t in threads:
        t.join()

    # T = end-time of the thread that finished LAST
    #     - start-time of the thread that started FIRST.
    first_start = min(s for s, _ in timings)
    last_end = max(e for _, e in timings)
    return last_end - first_start          # elapsed time in nanoseconds


# --------------------------------------------------------------------------- #
#  SEQUENTIAL run  (no threads)
# --------------------------------------------------------------------------- #
def run_sequentially(numbers=NUMBERS):
    start = time.perf_counter_ns()
    for n in numbers:
        factorial(n)
    end = time.perf_counter_ns()
    return end - start


# --------------------------------------------------------------------------- #
#  Run 10 rounds of an experiment and print per-round + average T.
# --------------------------------------------------------------------------- #
def run_experiment(label, runner, rounds=ROUNDS):
    print("\n" + "=" * 50)
    print(f"{label}")
    print("=" * 50)
    print(f"{'Round':<8}{'T (nanoseconds)':>22}")
    print("-" * 50)
    total = 0
    for r in range(1, rounds + 1):
        t = runner()
        total += t
        print(f"{r:<8}{t:>22,}")
    average = total / rounds
    print("-" * 50)
    print(f"{'Total':<8}{total:>22,} ns")
    print(f"{'Average':<8}{average:>22,.1f} ns")
    print("=" * 50)
    return total, average


def main():
    print("Computing 50!, 100! and 200! over", ROUNDS, "rounds each.\n")

    total_thread, avg_thread = run_experiment("WITH MULTITHREADING (3 threads)",
                                              run_with_threads)
    total_seq, avg_seq = run_experiment("WITHOUT MULTITHREADING (sequential)",
                                        run_sequentially)

    print("\n" + "#" * 50)
    print("SUMMARY")
    print("#" * 50)
    print(f"{'':27}{'Total (ns)':>16}{'Average (ns)':>18}")
    print(f"{'Multithreaded':27}{total_thread:>16,}{avg_thread:>18,.1f}")
    print(f"{'Sequential':27}{total_seq:>16,}{avg_seq:>18,.1f}")
    diff = avg_thread - avg_seq
    if diff > 0:
        print(f"Multithreading was SLOWER by {diff:,.1f} ns "
              f"({avg_thread / avg_seq:.2f}x).")
    else:
        print(f"Multithreading was FASTER by {-diff:,.1f} ns "
              f"({avg_seq / avg_thread:.2f}x).")
    print("#" * 50 + "\n")


if __name__ == "__main__":
    main()
