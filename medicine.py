"""
medicine.py
-----------
Entity class that represents a single pharmacy product (a Medicine).

This class is a plain data-holder (an "entity"/"model" class). Keeping it
separate from the data structure and from the user interface keeps the design
modular and reusable: the same Medicine class could be reused with a different
data structure (a database, a tree, etc.) without any changes.
"""


class Medicine:
    def __init__(self, med_id, name, category, price, quantity):
        # med_id   -> str : unique business key used for hashing & searching.
        #             Stored as a string because product codes such as
        #             "M001" / "PARA500" are alphanumeric, not pure numbers.
        # name     -> str : human-readable product name (e.g. "Paracetamol").
        # category -> str : type of item (e.g. "Tablet", "Syrup", "Supplement").
        # price    -> float : unit price; float because money has decimals.
        # quantity -> int  : units in stock; int because stock is a whole count.
        self.med_id = med_id
        self.name = name
        self.category = category
        self.price = float(price)
        self.quantity = int(quantity)

    def __str__(self):
        # Controls how a Medicine is printed in tables / search results.
        return (f"{self.med_id:<8} {self.name:<22} {self.category:<14} "
                f"RM{self.price:<8.2f} {self.quantity:<6}")

    def __repr__(self):
        return f"Medicine({self.med_id!r}, {self.name!r})"
