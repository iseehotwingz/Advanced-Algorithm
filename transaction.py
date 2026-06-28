"""
transaction.py
--------------
Entity class representing one customer transaction in an online shopping system.
Kept separate from the algorithms so it can be reused independently.
"""


class Transaction:
    def __init__(self, transaction_id, customer_name, product_name,
                 amount, transaction_date):
        # transaction_id   -> int   : unique numeric key; ints sort/compare fast
        #                             and are the key used by Merge/Binary search.
        # customer_name    -> str   : name of the customer.
        # product_name     -> str   : name of the product purchased.
        # amount           -> float : money spent (decimals -> float).
        # transaction_date -> str   : date in ISO "YYYY-MM-DD" format; stored as
        #                             a string so it prints and compares cleanly.
        self.transaction_id = int(transaction_id)
        self.customer_name = customer_name
        self.product_name = product_name
        self.amount = float(amount)
        self.transaction_date = transaction_date

    def __str__(self):
        return (f"{self.transaction_id:<6} {self.customer_name:<14} "
                f"{self.product_name:<18} RM{self.amount:<9.2f} "
                f"{self.transaction_date}")

    def __repr__(self):
        return f"Transaction(#{self.transaction_id})"
