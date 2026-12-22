# tracker.py
# Stores every income and expense. Saves and loads them from a text file.
# CONCEPTS USED: Classes and objects, inheritance, operator overloading,
#                user-defined exception (Module 4), files (Module 5),
#                regular expressions (Module 5), dictionaries (Module 3),
#                lists and string methods (Module 2)

import re

NEEDS = ["rent", "food", "bills", "health", "education", "travel", "emi"]


class InvalidAmountError(Exception):                 # CONCEPT: user-defined exception
    pass


class Transaction:                                   # CONCEPT: class
    def __init__(self, kind, category, amount, note):
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero")
        self.kind = kind
        self.category = category.strip().lower().replace(",", " ")   # CONCEPT: string methods
        self.amount = amount
        self.note = note.replace(",", " ")

    # CONCEPT: special method used by print()
    def __str__(self):
        name = self.category.title()
        return f"{self.kind:8} {name:14} Rs.{self.amount:>11,.2f}   {self.note}"

    def __lt__(self, other):                         # CONCEPT: operator overloading ( < )
        return self.amount < other.amount

    def to_line(self):
        return f"{self.kind},{self.category},{self.amount},{self.note}\n"


class Income(Transaction):                           # CONCEPT: inheritance
    def __init__(self, category, amount, note=""):
        super().__init__("income", category, amount, note)


class Expense(Transaction):                          # CONCEPT: inheritance
    def __init__(self, category, amount, note=""):
        super().__init__("expense", category, amount, note)

    def is_need(self):
        return self.category in NEEDS                # CONCEPT: 'in' operator on list


class FinanceTracker:
    def __init__(self, filename):
        self.filename = filename
        self.transactions = []                       # CONCEPT: list of objects
        self.load()

    def add(self, transaction):
        self.transactions.append(transaction)

    def delete(self, index):
        del self.transactions[index]                 # CONCEPT: deleting list elements

    def incomes(self):
        result = []
        for t in self.transactions:
            if t.kind == "income":
                result.append(t)
        return result

    def expenses(self):
        result = []
        for t in self.transactions:
            if t.kind == "expense":
                result.append(t)
        return result

    def total_income(self):
        total = 0
        for t in self.incomes():                     # CONCEPT: summing loop
            total = total + t.amount
        return total

    def total_expense(self):
        total = 0
        for t in self.expenses():
            total = total + t.amount
        return total

    def balance(self):
        return self.total_income() - self.total_expense()

    def category_totals(self):
        # CONCEPT: dictionary as a set of counters
        totals = {}
        for t in self.expenses():
            totals[t.category] = totals.get(t.category, 0) + t.amount
        return totals

    def needs_and_wants(self):
        needs = 0
        wants = 0
        for t in self.expenses():
            if t.is_need():
                needs = needs + t.amount
            else:
                wants = wants + t.amount
        return needs, wants                          # CONCEPT: tuple

    def biggest_expenses(self, count=3):
        # uses __lt__, then list slice
        return sorted(self.expenses(), reverse=True)[:count]

    def search(self, word):
        found = []
        for t in self.transactions:
            # CONCEPT: regex search
            if re.search(word, t.category + " " + t.note, re.IGNORECASE):
                found.append(t)
        return found

    def load(self):
        try:                                         # CONCEPT: try, except and open
            fhand = open(self.filename)
        except FileNotFoundError:
            print("No saved file found. Starting fresh.")
            return
        for line in fhand:                           # CONCEPT: reading a file line by line
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue                             # CONCEPT: continue
            parts = line.split(",")                  # CONCEPT: parsing lines
            if len(parts) < 4:
                print("Skipping bad line:", line)
                continue
            try:
                kind, category, amount, note = parts[0], parts[1], float(parts[2]), parts[3]
                if kind == "income":
                    self.add(Income(category, amount, note))
                else:
                    self.add(Expense(category, amount, note))
            except (ValueError, InvalidAmountError):
                print("Skipping bad line:", line)
        fhand.close()

    def save(self):
        fhand = open(self.filename, "w")             # CONCEPT: writing files
        for t in self.transactions:
            fhand.write(t.to_line())
        fhand.close()
