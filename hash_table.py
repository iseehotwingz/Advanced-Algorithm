"""
hash_table.py
-------------
A Hash Table that resolves collisions using LINEAR PROBING (open addressing).

Open addressing means every record is stored INSIDE the bucket array itself.
When two keys hash to the same index (a collision), linear probing simply moves
to the next slot ((index + 1) % size) until an empty slot is found.

Bucket structure: a single Python list of fixed size where each slot holds
either None (empty), a "tombstone" marker (deleted), or a (key, value) pair.
This is reusable for ANY key/value data, not just medicines.
"""


class HashTable:
    # Sentinel object used to mark a slot whose record was deleted.
    # Needed so that linear-probing searches do not stop early at a gap.
    _DELETED = object()

    def __init__(self, size=11):
        # A prime size reduces clustering and spreads keys more evenly.
        self.size = size
        self.count = 0
        # The "bucket" is one flat array; each slot = None / _DELETED / (key, value).
        self.buckets = [None] * self.size

    # ---- core hashing ------------------------------------------------------
    def _hash(self, key):
        """Map a key to an index in range [0, size-1]."""
        return hash(key) % self.size

    def _probe(self, index):
        """Linear probing step: advance one slot, wrapping around."""
        return (index + 1) % self.size

    # ---- public operations -------------------------------------------------
    def insert(self, key, value):
        """Insert/replace a record. Returns the number of probes used."""
        if self.count >= self.size:
            self._resize()

        index = self._hash(key)
        probes = 1
        first_deleted = None

        while self.buckets[index] is not None:
            slot = self.buckets[index]
            if slot is HashTable._DELETED:
                # Remember the first reusable deleted slot.
                if first_deleted is None:
                    first_deleted = index
            elif slot[0] == key:
                # Same key already exists -> update its value.
                self.buckets[index] = (key, value)
                return probes
            index = self._probe(index)
            probes += 1

        # Prefer reusing a tombstone slot if we passed one.
        target = first_deleted if first_deleted is not None else index
        self.buckets[target] = (key, value)
        self.count += 1
        return probes

    def search(self, key):
        """Return (value, probes) if found, else (None, probes)."""
        index = self._hash(key)
        probes = 1
        while self.buckets[index] is not None:
            slot = self.buckets[index]
            if slot is not HashTable._DELETED and slot[0] == key:
                return slot[1], probes        # found
            index = self._probe(index)
            probes += 1
            if probes > self.size:            # full loop -> stop
                break
        return None, probes                   # not found

    def delete(self, key):
        """Delete a record (optional feature). Returns True if removed."""
        index = self._hash(key)
        probes = 0
        while self.buckets[index] is not None:
            slot = self.buckets[index]
            if slot is not HashTable._DELETED and slot[0] == key:
                self.buckets[index] = HashTable._DELETED  # tombstone
                self.count -= 1
                return True
            index = self._probe(index)
            probes += 1
            if probes > self.size:
                break
        return False

    def _resize(self):
        """Grow the table (roughly double) and re-insert all live records."""
        old = self.buckets
        self.size = self.size * 2 + 1          # keep it odd-ish
        self.buckets = [None] * self.size
        self.count = 0
        for slot in old:
            if slot is not None and slot is not HashTable._DELETED:
                self.insert(slot[0], slot[1])

    def items(self):
        """Yield every live (key, value) pair (for displaying the table)."""
        for slot in self.buckets:
            if slot is not None and slot is not HashTable._DELETED:
                yield slot
