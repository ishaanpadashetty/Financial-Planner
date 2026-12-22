# gui.py
# FinPlan control panel window.  Run:  python gui.py
# The buttons call the SAME functions that main.py uses.
# Trick used: print() is sent to the Output box, and input() opens a small dialog box.
# CONCEPTS USED: functions, dictionaries/lists of tuples, try/except, user-defined
#                exception, classes (Module 1-4). tkinter is Python's built-in GUI library.

import builtins
import sys
import tkinter as tk
from tkinter import simpledialog, messagebox

import main
import advisor
import chatbot
import finance_calc as fc
from tracker import FinanceTracker


class Cancelled(Exception):                          # CONCEPT: user-defined exception
    pass


class OutputBox:                                     # CONCEPT: class
    # print() calls write(), so everything printed appears in the text box
    def write(self, text):
        output.insert("end", text)
        output.see("end")

    def flush(self):
        pass


def ask(prompt=""):
    # replaces input(): shows a dialog and returns what the user typed
    answer = simpledialog.askstring("FinPlan", prompt.strip(), parent=root)
    if answer is None:                               # user pressed Cancel
        raise Cancelled
    output.insert("end", prompt + answer + "\n")
    return answer


def update_status():
    status.config(text="Income: " + fc.money(tracker.total_income())
                       + "     Expense: " + fc.money(tracker.total_expense())
                       + "     Balance: " + fc.money(tracker.balance())
                       + "     |  " + str(len(tracker.transactions)) + " transactions")


def run(action):
    # wraps a menu function so Cancel does not crash the window
    def handler():
        output.insert("end", "\n" + "=" * 60 + "\n")
        try:
            action()
        except Cancelled:
            print("(cancelled)")
        update_status()
    return handler


def save():
    tracker.save()
    messagebox.showinfo("FinPlan", "Data saved.")


def close_window():
    choice = messagebox.askyesnocancel("FinPlan", "Save your data before closing?")
    if choice is None:                               # Cancel -> stay open
        return
    if choice:
        tracker.save()
    root.destroy()


def send_chat(event=None):
    question = chat_entry.get().strip()
    if question == "":
        return
    chat_entry.delete(0, "end")
    print("\nYou   :", question)
    print("FinBot:", chatbot.get_reply(question, chat_history))


# ---------------- window ----------------
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)   # sharp text on Windows laptops
except Exception:
    pass                                             # not Windows: nothing to do

root = tk.Tk()
root.title("FinPlan - Control Panel")

tk.Label(root, text="FinPlan  -  AI Based Personal Financial Planner",
         font=("Arial", 15, "bold")).grid(row=0, column=0, columnspan=2, pady=(10, 2))
status = tk.Label(root, text="", relief="sunken", anchor="w", font=("Arial", 10))
status.grid(row=1, column=0, columnspan=2, sticky="we", padx=10, pady=(4, 8))

left = tk.Frame(root)
left.grid(row=2, column=0, sticky="n", padx=(10, 5))

# CONCEPT: dictionary of lists of tuples -> (button text, function to run)
panels = {
    "Money Tracker": [
        ("Add income", lambda: main.add_transaction(tracker, "income")),
        ("Add expense", lambda: main.add_transaction(tracker, "expense")),
        ("View all transactions", lambda: main.view_transactions(tracker)),
        ("Delete a transaction", lambda: main.delete_transaction(tracker)),
        ("Expense summary", lambda: main.expense_summary(tracker)),
        ("Search transactions", lambda: main.search_transactions(tracker)),
    ],
    "Planners": [
        ("50/30/20 budget plan", lambda: main.budget_plan(tracker)),
        ("Savings goal planner", main.goal_planner),
        ("Loan EMI calculator", main.emi_calculator),
        ("SIP investment growth", main.sip_calculator),
        ("Income tax estimate", main.tax_estimate),
        ("Retirement planner", main.retirement_planner),
    ],
    "AI Advisor": [
        ("Financial health check", lambda: main.health_check(tracker)),
        ("Investment suggestion", main.investment_suggestion),
        ("Tip of the day", lambda: print("Tip:", advisor.tip_of_the_day())),
    ],
}

for title in panels:                                 # CONCEPT: looping through a dictionary
    box = tk.LabelFrame(left, text=" " + title + " ", padx=8, pady=6)
    box.pack(fill="x", pady=4)
    for text, action in panels[title]:               # CONCEPT: tuple assignment in loop
        tk.Button(box, text=text, width=26, anchor="w", padx=6,
                  command=run(action)).pack(pady=1)

bottom = tk.Frame(left)
bottom.pack(fill="x", pady=8)
tk.Button(bottom, text="Save", width=12, command=save).pack(side="left")
tk.Button(bottom, text="Save and Exit", width=12, command=close_window).pack(side="right")

right = tk.Frame(root)
right.grid(row=2, column=1, sticky="nsew", padx=(5, 10))
root.columnconfigure(1, weight=1)
root.rowconfigure(2, weight=1)

out_box = tk.LabelFrame(right, text=" Output ", padx=6, pady=6)
out_box.pack(fill="both", expand=True)
scroll = tk.Scrollbar(out_box)
scroll.pack(side="right", fill="y")
output = tk.Text(out_box, font=("Courier New", 10), wrap="word", width=76, height=26,
                 yscrollcommand=scroll.set)
output.pack(fill="both", expand=True)
scroll.config(command=output.yview)
tk.Button(out_box, text="Clear output", command=lambda: output.delete("1.0", "end")).pack(anchor="e", pady=(4, 0))

chat_box = tk.LabelFrame(right, text=" Ask FinBot (chatbot) ", padx=6, pady=6)
chat_box.pack(fill="x", pady=(6, 10))
chat_entry = tk.Entry(chat_box, font=("Arial", 11))
chat_entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
chat_entry.bind("<Return>", send_chat)
tk.Button(chat_box, text="Send", width=10, command=send_chat).pack(side="right")

# ---------------- connect print/input to the window ----------------
sys.stdout = OutputBox()
builtins.input = ask
chat_history = []

tracker = FinanceTracker(main.DEFAULT_FILE)
print("Welcome to FinPlan!")
print("Loaded", len(tracker.transactions), "transactions from data/transactions.txt")
print("Tip of the day:", advisor.tip_of_the_day())
if chatbot.API_KEY == "":
    print("FinBot is in offline mode (set ANTHROPIC_API_KEY for online AI).")
print("\nClick any button on the left to begin.")
update_status()

root.protocol("WM_DELETE_WINDOW", close_window)
root.mainloop()
