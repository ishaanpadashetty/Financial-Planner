# FinPlan - AI Based Personal Financial Planner

A menu-driven Python program that tracks income and expenses, runs finance
calculators and gives rule-based "AI" advice. It also has a chatbot (FinBot).

## How to run
Easiest: double-click **Start FinPlan (window).bat** in the project folder.

Or from terminal / PowerShell:
    cd FinPlan
    python gui.py      (control panel window with buttons)
    python main.py     (same program as a text menu in the terminal)

In the window: click a button on the left, type the values in the small boxes
that pop up, and the result appears in the Output box. Type questions for the
chatbot in the "Ask FinBot" box at the bottom and press Enter.
In the text menu: press Enter when it asks for the file name, then type 0-15.

## Turning on the online AI chatbot (optional)
Without a key FinBot answers from its own keyword list (offline mode).
To let it answer any question using Claude AI:
    pip install anthropic
    set ANTHROPIC_API_KEY=your-key-here      (Windows CMD)
    $env:ANTHROPIC_API_KEY="your-key-here"   (PowerShell)
    python main.py

## Files
| File              | What it does                                      |
|-------------------|---------------------------------------------------|
| gui.py            | Control panel window (tkinter) using main.py's functions |
| main.py           | Text menu, reads user input, calls the other files |
| finance_calc.py   | Money formulas: EMI, SIP, tax, goal, retirement   |
| tracker.py        | Classes for income/expense, file save/load, search|
| advisor.py        | Rule-based AI: health score, investment plan, tips|
| chatbot.py        | FinBot chatbot (offline + online API mode)        |
| data/transactions.txt | Sample data (one month)                       |

## Where each syllabus concept is used (search "CONCEPT" in the code)
| Module | Concept                               | Where                                                   |
|--------|---------------------------------------|---------------------------------------------------------|
| 1 | Variables, expressions, operators          | every file, e.g. finance_calc.calculate_emi              |
| 1 | Modulus operator                           | finance_calc.sip_growth (month % 12)                     |
| 1 | input() and type conversion                | main.get_number                                          |
| 1 | if / elif / else, chained, nested          | advisor.financial_health, main.main                      |
| 1 | try / except                               | main.get_number, tracker.load, chatbot.start_chat        |
| 1 | while loop, infinite loop, break, continue | main.main, main.get_number, chatbot.start_chat           |
| 1 | for loop, counting and summing loops       | tracker.total_income, finance_calc.sip_growth            |
| 2 | String methods, slicing, `in`              | tracker.Transaction, chatbot.offline_reply               |
| 2 | String repetition (text bar chart)         | main.expense_summary, main.health_check                  |
| 2 | Lists, append, del, sort, slices           | tracker.FinanceTracker (add, delete, biggest_expenses)   |
| 2 | Parsing lines with split()                 | tracker.load                                             |
| 2 | Format operator (%)                        | advisor.financial_health                                 |
| 3 | Dictionary as a set of counters            | tracker.category_totals                                  |
| 3 | Looping through dictionaries               | main.expense_summary, chatbot.offline_reply              |
| 3 | Tuples, tuple assignment                   | finance_calc.calculate_emi, finance_calc.TAX_SLABS       |
| 3 | Tuples as keys in a dictionary             | advisor.ALLOCATION                                       |
| 3 | Functions, parameters, return values       | all of finance_calc.py                                   |
| 3 | math module                                | finance_calc (math.pow, math.ceil)                       |
| 3 | random module                              | advisor.tip_of_the_day                                   |
| 4 | Classes and objects                        | tracker.Transaction, tracker.FinanceTracker              |
| 4 | Inheritance                                | tracker.Income, tracker.Expense                          |
| 4 | Operator overloading (__lt__, __str__)     | tracker.Transaction                                      |
| 4 | User-defined exception                     | tracker.InvalidAmountError                               |
| 5 | Regular expressions                        | tracker.search, chatbot.offline_reply (re.findall)       |
| 5 | Reading / writing files, user file name    | tracker.load, tracker.save, main.main                    |

Note: tax rules are FY 2025-26 new regime and are only an estimate.
Returns used for SIP and investment plans are assumed averages, not guaranteed.
