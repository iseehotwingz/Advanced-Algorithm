"""
pharmacy_system.py
------------------
Command-Line Pharmacy Inventory System built on top of the linear-probing
HashTable (hash_table.py) and the Medicine entity class (medicine.py).

Features
  Mandatory : Display all, Insert, Search
  Optional  : Edit, Delete
  Experiment: Performance comparison  Hash Table search  vs  1-D array search
"""

import time
import random
import string

from medicine import Medicine
from hash_table import HashTable


# --------------------------------------------------------------------------- #
#  Sample data + helpers
# --------------------------------------------------------------------------- #
def load_sample_data():
    """Predefined sample medicine records (no hardcoding inside logic)."""
    return [
        Medicine("M001", "Paracetamol 500mg", "Tablet", 5.50, 120),
        Medicine("M002", "Amoxicillin 250mg", "Capsule", 12.00, 80),
        Medicine("M003", "Cough Syrup", "Syrup", 8.75, 60),
        Medicine("M004", "Vitamin C 1000mg", "Supplement", 15.20, 200),
        Medicine("M005", "Ibuprofen 400mg", "Tablet", 6.40, 95),
        Medicine("M006", "Loratadine 10mg", "Tablet", 9.90, 70),
        Medicine("M007", "ORS Sachet", "Powder", 2.30, 300),
        Medicine("M008", "Antacid Suspension", "Syrup", 7.10, 50),
    ]


def build_table(records, size=17):
    """Insert a list of Medicine objects into a fresh HashTable."""
    table = HashTable(size=size)
    for med in records:
        table.insert(med.med_id, med)
    return table


HEADER = f"{'ID':<8} {'NAME':<22} {'CATEGORY':<14} {'PRICE':<10} {'QTY':<6}"
LINE = "-" * 62


# --------------------------------------------------------------------------- #
#  Inventory operations (each works through the HashTable abstraction)
# --------------------------------------------------------------------------- #
def display_all(table):
    print("\n" + LINE)
    print("CURRENT PHARMACY INVENTORY")
    print(LINE)
    print(HEADER)
    print(LINE)
    rows = list(table.items())
    if not rows:
        print("  (inventory is empty)")
    for _, med in sorted(rows, key=lambda kv: kv[0]):
        print(med)
    print(LINE)
    print(f"Total records: {table.count}\n")


def insert_record(table):
    print("\n--- Insert New Medicine ---")
    med_id = input("ID        : ").strip().upper()
    if table.search(med_id)[0] is not None:
        print(f"!! ID '{med_id}' already exists. Use Edit instead.\n")
        return
    name = input("Name      : ").strip()
    category = input("Category  : ").strip()
    try:
        price = float(input("Price (RM): ").strip())
        quantity = int(input("Quantity  : ").strip())
    except ValueError:
        print("!! Price/Quantity must be numeric. Insert cancelled.\n")
        return
    probes = table.insert(med_id, Medicine(med_id, name, category, price, quantity))
    print(f"Inserted '{name}' using {probes} probe(s).\n")


def search_record(table):
    print("\n--- Search Medicine ---")
    med_id = input("Enter ID to search: ").strip().upper()
    med, probes = table.search(med_id)
    if med is not None:
        print("Record found:")
        print(HEADER)
        print(med)
    else:
        print(f"No record found for ID '{med_id}'.")
    print(f"(Hash table used {probes} probe(s).)\n")


def edit_record(table):
    print("\n--- Edit Medicine (optional) ---")
    med_id = input("Enter ID to edit: ").strip().upper()
    med, _ = table.search(med_id)
    if med is None:
        print(f"No record found for ID '{med_id}'.\n")
        return
    print("Leave blank to keep the current value.")
    name = input(f"Name [{med.name}]: ").strip() or med.name
    category = input(f"Category [{med.category}]: ").strip() or med.category
    price_in = input(f"Price [{med.price}]: ").strip()
    qty_in = input(f"Quantity [{med.quantity}]: ").strip()
    price = float(price_in) if price_in else med.price
    quantity = int(qty_in) if qty_in else med.quantity
    table.insert(med_id, Medicine(med_id, name, category, price, quantity))
    print("Record updated.\n")


def delete_record(table):
    print("\n--- Delete Medicine (optional) ---")
    med_id = input("Enter ID to delete: ").strip().upper()
    if table.delete(med_id):
        print(f"Record '{med_id}' deleted.\n")
    else:
        print(f"No record found for ID '{med_id}'.\n")


# --------------------------------------------------------------------------- #
#  Q1 #4 : Performance experiment  Hash Table vs 1-D Array
# --------------------------------------------------------------------------- #
def _random_id(i):
    return f"M{i:05d}"


def performance_experiment(n_records=10000, n_searches=2000):
    """
    Insert the SAME data into a HashTable and a 1-D array (Python list),
    then time many searches (existing + non-existing keys) in each.
    """
    print("\n" + "=" * 62)
    print(f"PERFORMANCE EXPERIMENT  (records={n_records}, searches={n_searches})")
    print("=" * 62)

    # 1. Build identical datasets ------------------------------------------------
    records = [Medicine(_random_id(i), f"Drug{i}", "Tablet", 1.0 + i % 50, i % 500)
               for i in range(n_records)]

    table = HashTable(size=n_records * 2 + 1)     # low load factor
    array = []                                    # the 1-D array
    for med in records:
        table.insert(med.med_id, med)
        array.append(med)

    # 2. Prepare search keys: half existing, half non-existing -------------------
    existing_keys = [random.choice(records).med_id for _ in range(n_searches // 2)]
    missing_keys = [f"X{i:05d}" for i in range(n_searches - len(existing_keys))]
    search_keys = existing_keys + missing_keys
    random.shuffle(search_keys)

    # 3. Time the HASH TABLE searches -------------------------------------------
    start = time.perf_counter()
    for key in search_keys:
        table.search(key)
    hash_time = time.perf_counter() - start

    # 4. Time the 1-D ARRAY (linear search) -------------------------------------
    def linear_search(arr, key):
        for item in arr:
            if item.med_id == key:
                return item
        return None

    start = time.perf_counter()
    for key in search_keys:
        linear_search(array, key)
    array_time = time.perf_counter() - start

    # 5. Report ------------------------------------------------------------------
    print(f"{'Structure':<22}{'Total time (s)':<18}{'Avg per search (ms)':<22}")
    print("-" * 62)
    print(f"{'Hash Table (probing)':<22}{hash_time:<18.6f}"
          f"{(hash_time / len(search_keys) * 1000):<22.6f}")
    print(f"{'1-D Array (linear)':<22}{array_time:<18.6f}"
          f"{(array_time / len(search_keys) * 1000):<22.6f}")
    print("-" * 62)
    if hash_time > 0:
        print(f"Hash table is approximately {array_time / hash_time:,.1f}x faster.")
    print("=" * 62 + "\n")
    return hash_time, array_time


# --------------------------------------------------------------------------- #
#  Menu loop
# --------------------------------------------------------------------------- #
def main():
    table = build_table(load_sample_data())
    menu = """
************ PHARMACY INVENTORY SYSTEM ************
1. Display all medicines
2. Insert a medicine
3. Search a medicine
4. Edit a medicine        (optional)
5. Delete a medicine      (optional)
6. Run performance experiment (Hash Table vs Array)
0. Quit
**************************************************"""
    actions = {
        "1": lambda: display_all(table),
        "2": lambda: insert_record(table),
        "3": lambda: search_record(table),
        "4": lambda: edit_record(table),
        "5": lambda: delete_record(table),
        "6": lambda: performance_experiment(),
    }
    while True:
        print(menu)
        choice = input("Enter your choice (0 - 6): ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
