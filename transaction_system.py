"""
transaction_system.py
----------------------
Menu-driven program for the online-shopping transaction dataset.

Mandatory features
  a) Display all transactions
  b) Sort transactions using Merge Sort
  c) Search a transaction using Binary Search
  d) Search a transaction using Linear Search (for comparison)

Optional features implemented
  - Insert a transaction dynamically
  - Sort based on a different attribute (amount)
  - Count recursive calls made during Merge Sort
  - Display time-complexity analysis in tabular format
  - Performance comparison (Merge Sort, Binary Search, Linear Search) by timing
"""

import time

from transaction import Transaction
import algorithms as algo


# --------------------------------------------------------------------------- #
#  Dataset (initially UNSORTED) -- 15 records (within the 10..30 range)
# --------------------------------------------------------------------------- #
def load_dataset():
    raw = [
        (105, "Alice",   "Wireless Mouse",  79.90,  "2026-01-04"),
        (102, "Bob",     "USB-C Cable",     19.50,  "2026-01-02"),
        (118, "Charlie", "Mechanical KB",  249.00,  "2026-02-11"),
        (101, "Diana",   "Laptop Stand",    55.00,  "2026-01-01"),
        (110, "Ethan",   "Webcam 1080p",   135.75,  "2026-01-20"),
        (107, "Fiona",   "HDMI Adapter",    29.90,  "2026-01-09"),
        (115, "George",  "SSD 1TB",        320.00,  "2026-02-05"),
        (103, "Hana",    "Mouse Pad",       15.00,  "2026-01-03"),
        (120, "Ivan",    "Monitor 27in",   899.00,  "2026-02-18"),
        (109, "Julia",   "Phone Case",      25.25,  "2026-01-15"),
        (113, "Kevin",   "Power Bank",      89.00,  "2026-01-28"),
        (104, "Laura",   "Earphones",       49.90,  "2026-01-04"),
        (117, "Mike",    "Router AX",      210.00,  "2026-02-09"),
        (108, "Nora",    "Stylus Pen",      39.00,  "2026-01-12"),
        (112, "Oscar",   "Desk Lamp",       62.50,  "2026-01-25"),
    ]
    return [Transaction(*r) for r in raw]


HEADER = f"{'ID':<6} {'CUSTOMER':<14} {'PRODUCT':<18} {'AMOUNT':<11} {'DATE'}"
LINE = "-" * 62


def show(data, title="TRANSACTIONS"):
    print("\n" + LINE)
    print(title)
    print(LINE)
    print(HEADER)
    print(LINE)
    for t in data:
        print(t)
    print(LINE)
    print(f"Total: {len(data)} records\n")


# --------------------------------------------------------------------------- #
#  Menu actions
# --------------------------------------------------------------------------- #
def display_all(state):
    show(state["data"], "ALL TRANSACTIONS (current order)")


def sort_merge(state):
    algo.reset_merge_counter()
    before = list(state["data"])
    show(before, "BEFORE SORTING")
    sorted_data = algo.merge_sort(state["data"], key=lambda t: t.transaction_id)
    state["data"] = sorted_data
    state["sorted_by"] = "transaction_id"
    show(sorted_data, "AFTER MERGE SORT (by transaction_id)")
    print(f"Recursive merge_sort calls made: {algo.merge_call_count}\n")


def sort_by_amount(state):
    algo.reset_merge_counter()
    sorted_data = algo.merge_sort(state["data"], key=lambda t: t.amount)
    state["data"] = sorted_data
    state["sorted_by"] = "amount"
    show(sorted_data, "AFTER MERGE SORT (by amount)")
    print(f"Recursive merge_sort calls made: {algo.merge_call_count}\n")


def _ensure_sorted_by_id(state):
    """Binary search needs the data sorted by transaction_id first."""
    if state.get("sorted_by") != "transaction_id":
        state["data"] = algo.merge_sort(state["data"],
                                        key=lambda t: t.transaction_id)
        state["sorted_by"] = "transaction_id"
        print("(Data auto-sorted by transaction_id for binary search.)")


def search_binary(state):
    _ensure_sorted_by_id(state)
    try:
        target = int(input("Enter transaction_id to search: ").strip())
    except ValueError:
        print("!! transaction_id must be a number.\n")
        return
    result = algo.binary_search(state["data"], target)
    if result:
        print("Binary Search -> FOUND:")
        print(HEADER); print(result, "\n")
    else:
        print(f"Binary Search -> transaction_id {target} NOT found.\n")


def search_linear(state):
    try:
        target = int(input("Enter transaction_id to search: ").strip())
    except ValueError:
        print("!! transaction_id must be a number.\n")
        return
    result = algo.linear_search(state["data"], target)
    if result:
        print("Linear Search -> FOUND:")
        print(HEADER); print(result, "\n")
    else:
        print(f"Linear Search -> transaction_id {target} NOT found.\n")


def insert_transaction(state):
    print("\n--- Insert New Transaction ---")
    try:
        tid = int(input("transaction_id : ").strip())
        if algo.linear_search(state["data"], tid):
            print("!! That transaction_id already exists.\n")
            return
        name = input("customer_name  : ").strip()
        product = input("product_name   : ").strip()
        amount = float(input("amount (RM)    : ").strip())
        date = input("date YYYY-MM-DD: ").strip()
    except ValueError:
        print("!! Invalid numeric input. Cancelled.\n")
        return
    state["data"].append(Transaction(tid, name, product, amount, date))
    state["sorted_by"] = None
    print("Transaction added.\n")


def performance_and_complexity(state):
    """Time Merge Sort vs Binary Search vs Linear Search + complexity table."""
    import random
    n = 20000
    big = [Transaction(i, f"Cust{i}", "Item", float(i), "2026-01-01")
           for i in range(n)]
    random.shuffle(big)

    start = time.perf_counter()
    sorted_big = algo.merge_sort(big)
    merge_t = time.perf_counter() - start

    target = sorted_big[n // 2].transaction_id
    start = time.perf_counter()
    for _ in range(1000):
        algo.binary_search(sorted_big, target)
    binary_t = (time.perf_counter() - start) / 1000

    start = time.perf_counter()
    for _ in range(1000):
        algo.linear_search(sorted_big, target)
    linear_t = (time.perf_counter() - start) / 1000

    print("\n" + "=" * 62)
    print(f"PERFORMANCE  (n = {n:,} records)")
    print("=" * 62)
    print(f"Merge Sort (whole dataset) : {merge_t*1000:>12.4f} ms")
    print(f"Binary Search (avg/search) : {binary_t*1e6:>12.4f} us")
    print(f"Linear Search (avg/search) : {linear_t*1e6:>12.4f} us")
    print("-" * 62)
    print("TIME COMPLEXITY ANALYSIS")
    print("-" * 62)
    print(f"{'Operation':<18}{'Best':<12}{'Average':<14}{'Worst':<12}")
    print(f"{'Merge Sort':<18}{'O(n log n)':<12}{'O(n log n)':<14}{'O(n log n)':<12}")
    print(f"{'Binary Search':<18}{'O(1)':<12}{'O(log n)':<14}{'O(log n)':<12}")
    print(f"{'Linear Search':<18}{'O(1)':<12}{'O(n)':<14}{'O(n)':<12}")
    print("=" * 62 + "\n")


# --------------------------------------------------------------------------- #
#  Menu loop
# --------------------------------------------------------------------------- #
def main():
    state = {"data": load_dataset(), "sorted_by": None}
    menu = """
********** TRANSACTION MANAGEMENT SYSTEM **********
--- Mandatory ---
1. Display all transactions
2. Sort transactions (Merge Sort, by ID)
3. Search transaction (Binary Search)
4. Search transaction (Linear Search)
--- Optional ---
5. Insert a transaction dynamically
6. Sort by amount (Merge Sort)
7. Performance + time-complexity table
0. Quit
**************************************************"""
    actions = {
        "1": display_all, "2": sort_merge, "3": search_binary,
        "4": search_linear, "5": insert_transaction, "6": sort_by_amount,
        "7": performance_and_complexity,
    }
    while True:
        print(menu)
        choice = input("Enter your choice (0 - 7): ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(state)
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
