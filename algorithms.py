"""
algorithms.py
-------------
Divide-and-Conquer algorithms for the transaction system.

  * merge_sort   -> Divide and Conquer SORT  (recursive)
  * binary_search-> Divide and Conquer SEARCH (recursive)
  * linear_search-> simple sequential search (for comparison only)

A `key` function is passed in so the same algorithms can sort/search on ANY
attribute (transaction_id, amount, ...). This avoids hardcoding and makes the
code reusable.
"""

# A module-level counter so the menu can report recursive calls (optional feature).
merge_call_count = 0


def reset_merge_counter():
    global merge_call_count
    merge_call_count = 0


# --------------------------------------------------------------------------- #
#  MERGE SORT  (Divide and Conquer)
# --------------------------------------------------------------------------- #
def merge_sort(data, key=lambda t: t.transaction_id):
    """Return a NEW sorted list. Original list is left unchanged."""
    global merge_call_count
    merge_call_count += 1

    # ---- BASE CASE: a list of 0 or 1 element is already sorted -------------
    if len(data) <= 1:
        return data

    # ---- DIVIDE: split the list into two halves ---------------------------
    mid = len(data) // 2
    left = merge_sort(data[:mid], key)     # CONQUER: sort the left half
    right = merge_sort(data[mid:], key)    # CONQUER: sort the right half

    # ---- COMBINE: merge the two sorted halves back together ---------------
    return _merge(left, right, key)


def _merge(left, right, key):
    """Combine step: merge two already-sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Pick the smaller front element of the two halves.
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # One half may still have leftovers (already sorted) -> append them.
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# --------------------------------------------------------------------------- #
#  BINARY SEARCH  (Divide and Conquer) -- requires a SORTED list
# --------------------------------------------------------------------------- #
def binary_search(data, target, key=lambda t: t.transaction_id,
                  low=None, high=None):
    """Recursively search a sorted list. Return the matching item or None."""
    if low is None:
        low, high = 0, len(data) - 1

    # ---- BASE CASE: search space is empty -> not found --------------------
    if low > high:
        return None

    # ---- DIVIDE: look at the middle element -------------------------------
    mid = (low + high) // 2
    mid_key = key(data[mid])

    # ---- CONQUER: recurse into the half that can contain the target -------
    if mid_key == target:
        return data[mid]                                   # found
    elif target < mid_key:
        return binary_search(data, target, key, low, mid - 1)   # left half
    else:
        return binary_search(data, target, key, mid + 1, high)  # right half


# --------------------------------------------------------------------------- #
#  LINEAR SEARCH  (sequential -- for performance comparison)
# --------------------------------------------------------------------------- #
def linear_search(data, target, key=lambda t: t.transaction_id):
    """Check each element one by one. Works on unsorted data too."""
    for item in data:
        if key(item) == target:
            return item
    return None
