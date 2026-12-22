# main.py
# FinPlan - AI Based Personal Financial Planner
# Run this file:  python main.py
# CONCEPTS USED: while loop with menu (Module 1), input and type conversion (Module 1),
#                try/except (Module 1), functions (Module 3), modules (import)

import os
import finance_calc as fc
import advisor
import chatbot
from tracker import FinanceTracker, Income, Expense, InvalidAmountError

LINE = "-" * 60                                      # CONCEPT: string repetition
# data file is kept next to this program, so it works from any folder
FOLDER = os.path.dirname(os.path.abspath(__file__))
DEFAULT_FILE = os.path.join(FOLDER, "data", "transactions.txt")


def get_number(prompt):
    # keeps asking until the user types a valid number
    while True:
        try:
            value = float(input(prompt))             # CONCEPT: type conversion
            if value < 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:                           # CONCEPT: try and except
            print("That is not a number. Try again.")


def show_menu():
    print("\n" + "=" * 60)
    print("       FinPlan - AI Based Personal Financial Planner")
    print("=" * 60)
    print(" TRACKER                      PLANNERS")
    print("  1. Add income                7. 50/30/20 budget plan")
    print("  2. Add expense               8. Savings goal planner")
    print("  3. View all transactions     9. Loan EMI calculator")
    print("  4. Delete a transaction     10. SIP investment growth")
    print("  5. Expense summary          11. Income tax estimate")
    print("  6. Search transactions      12. Retirement planner")
    print()
    print(" AI ADVISOR")
    print(" 13. Financial health check   15. Ask FinBot (chatbot)")
    print(" 14. Investment suggestion     0. Save and exit")
    print(LINE)


def add_transaction(tracker, kind):
    category = input("Category (e.g. salary, rent, food, shopping): ")
    amount = get_number("Amount: Rs. ")
    note = input("Note: ")
    try:
        if kind == "income":
            tracker.add(Income(category, amount, note))
        else:
            tracker.add(Expense(category, amount, note))
        print("Saved.")
    # CONCEPT: catching user-defined exception
    except InvalidAmountError as error:
        print("Error:", error)


def view_transactions(tracker):
    print(LINE)
    if len(tracker.transactions) == 0:
        print("No transactions yet.")
        return
    number = 1
    for t in tracker.transactions:                   # CONCEPT: traversing a list
        print(f"{number:3}. {t}")
        number = number + 1
    print(LINE)
    print("Total income  :", fc.money(tracker.total_income()))
    print("Total expense :", fc.money(tracker.total_expense()))
    print("Balance       :", fc.money(tracker.balance()))


def delete_transaction(tracker):
    view_transactions(tracker)
    number = int(get_number("Enter number to delete: "))
    if 1 <= number <= len(tracker.transactions):
        tracker.delete(number - 1)
        print("Deleted.")
    else:
        print("Invalid number.")


def expense_summary(tracker):
    totals = tracker.category_totals()
    spent = tracker.total_expense()
    if spent == 0:
        print("No expenses yet.")
        return
    print(LINE)
    print("Category        Amount        Share")
    for category in totals:                          # CONCEPT: looping through a dictionary
        percent = totals[category] / spent * 100
        bar = "#" * int(percent / 2)                 # simple text bar chart
        amount = fc.money(totals[category])
        print(f"{category.title():14} {amount:>13}  {percent:5.1f}% {bar}")
    needs, wants = tracker.needs_and_wants()
    print(LINE)
    print("Needs:", fc.money(needs), "  Wants:", fc.money(wants))
    print("Top 3 expenses:")
    for t in tracker.biggest_expenses(3):
        print("   ", t)


def search_transactions(tracker):
    word = input("Search word (e.g. food, rent, swiggy): ")
    results = tracker.search(word)
    print(len(results), "match(es) found")
    for t in results:
        print("   ", t)


def budget_plan(tracker):
    income = tracker.total_income()
    if income == 0:
        income = get_number("Monthly income: Rs. ")
    print(LINE)
    print("Suggested budget for income", fc.money(income))
    plan = fc.budget_50_30_20(income)
    for part, amount in plan.items():                # CONCEPT: dictionary items as tuples
        print(f"  {part:15} {fc.money(amount):>14}")
    needs, wants = tracker.needs_and_wants()
    if needs + wants > 0:
        print("\nYour actual spending:")
        for name, actual, limit in [("Needs", needs, plan["Needs (50%)"]),
                                    ("Wants", wants, plan["Wants (30%)"])]:
            if actual > limit:
                status = "(over budget)"
            else:
                status = "(ok)"
            print(f"  {name:15} {fc.money(actual):>14} {status}")
        print(f"  {'Saved':15} {fc.money(tracker.balance()):>14}")


def goal_planner():
    goal_name = input("What is your goal (e.g. laptop, bike, trip): ")
    goal = get_number("Goal amount: Rs. ")
    saved = get_number("Already saved: Rs. ")
    monthly = get_number("You can save per month: Rs. ")
    months = fc.months_to_reach_goal(goal, saved, monthly)
    print(LINE)
    if months == -1:
        print("You need to save something every month to reach a goal.")
    elif months == 0:
        print("You already have enough for your", goal_name + "!")
    else:
        years = months / 12
        print(f"You will reach your {goal_name} goal in {months} months ({years:.1f} years).")
        target = int(get_number("Want it sooner? Enter target months: "))
        if target > 0:
            needed = fc.monthly_saving_needed(goal, saved, target)
            print("Then save", fc.money(needed), "per month.")


def emi_calculator():
    loan = get_number("Loan amount: Rs. ")
    rate = get_number("Interest rate per year (%): ")
    years = int(get_number("Years: "))
    if years == 0:
        print("Years must be at least 1.")
        return
    emi, total, interest = fc.calculate_emi(loan, rate, years)   # CONCEPT: tuple assignment
    print(LINE)
    print("Monthly EMI      :", fc.money(emi))
    print("Total interest   :", fc.money(interest))
    print("Total payment    :", fc.money(total))


def sip_calculator():
    monthly = get_number("Monthly SIP amount: Rs. ")
    rate = get_number("Expected return per year (%): ")
    years = int(get_number("Years: "))
    table = fc.sip_growth(monthly, rate, years)
    print(LINE)
    print("Year     Invested           Value")
    for year, invested, value in table:
        print(f"{year:4} {fc.money(invested):>14} {fc.money(value):>16}")
    if len(table) > 0:
        gain = table[-1][2] - table[-1][1]
        print("Wealth gained:", fc.money(gain))


def tax_estimate():
    income = get_number("Yearly income (CTC): Rs. ")
    tax, taxable = fc.calculate_income_tax(income)
    print(LINE)
    print("Taxable income   :", fc.money(taxable))
    print("Estimated tax    :", fc.money(tax))
    print("Monthly in-hand  :", fc.money((income - tax) / 12))
    print("(New regime FY 2025-26, approximate)")


def retirement_planner():
    age = int(get_number("Your age: "))
    retire_age = int(get_number("Retire at age: "))
    expense = get_number("Monthly expense today: Rs. ")
    if retire_age <= age:
        print("Retirement age must be more than current age.")
        return
    years, expense_then, corpus = fc.retirement_corpus(age, retire_age, expense)
    print(LINE)
    print(f"Years left to retire        : {years}")
    print("Monthly expense at that time:", fc.money(expense_then))
    print("Money needed at retirement  :", fc.money(corpus))


def health_check(tracker):
    income = tracker.total_income()
    expense = tracker.total_expense()
    needs, wants = tracker.needs_and_wants()
    savings = get_number("Total savings you have now: Rs. ")
    emi = get_number("Total monthly EMI: Rs. ")
    score, grade, advice = advisor.financial_health(income, expense, needs, savings, emi)
    print(LINE)
    print(f"Financial health score: {score}/100  ({grade})")
    print("[" + "#" * (score // 5) + "." * (20 - score // 5) + "]")
    print("Advice:")
    for line in advice:
        print(" -", line)
    print("Emergency fund needed:", fc.money(fc.emergency_fund_needed(expense)))


def investment_suggestion():
    age = int(get_number("Your age: "))
    monthly = get_number("Amount you can invest per month: Rs. ")
    print("Answer y or n:")
    points = 0
    questions = ["Can you stay calm if your investment falls 20%? ",
                 "Will you stay invested for more than 5 years? ",
                 "Do you have an emergency fund already? "]
    for q in questions:
        if input(q).strip().lower().startswith("y"):
            points = points + 1
    group, risk, plan = advisor.investment_plan(age, points)
    print(LINE)
    print(f"Profile: {group} investor, {risk} risk")
    total_value = 0
    for asset in plan:
        amount = monthly * plan[asset] / 100
        rate = advisor.EXPECTED_RETURN[asset]
        value = fc.sip_growth(amount, rate, 10)[-1][2]
        total_value = total_value + value
        share = plan[asset]
        print(f"  {asset:7} {share:3}%  {fc.money(amount):>12}/month  (about {rate}% a year)")
    print("Estimated value after 10 years:", fc.money(total_value))


def main():
    print("Welcome to FinPlan!")
    filename = input("Data file name (press Enter for data/transactions.txt): ").strip()
    if filename == "":
        filename = DEFAULT_FILE
    tracker = FinanceTracker(filename)
    print("Loaded", len(tracker.transactions), "transactions.")
    print("Tip of the day:", advisor.tip_of_the_day())

    while True:                                      # CONCEPT: infinite loop with break
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_transaction(tracker, "income")
        elif choice == "2":
            add_transaction(tracker, "expense")
        elif choice == "3":
            view_transactions(tracker)
        elif choice == "4":
            delete_transaction(tracker)
        elif choice == "5":
            expense_summary(tracker)
        elif choice == "6":
            search_transactions(tracker)
        elif choice == "7":
            budget_plan(tracker)
        elif choice == "8":
            goal_planner()
        elif choice == "9":
            emi_calculator()
        elif choice == "10":
            sip_calculator()
        elif choice == "11":
            tax_estimate()
        elif choice == "12":
            retirement_planner()
        elif choice == "13":
            health_check(tracker)
        elif choice == "14":
            investment_suggestion()
        elif choice == "15":
            chatbot.start_chat()
        elif choice == "0":
            tracker.save()
            print("Data saved to", filename, "- Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
        input("\nPress Enter to continue...")


# run the menu only when this file is started directly (not when gui.py imports it)
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):           # Ctrl+C or input closed
        print("\nProgram stopped. Unsaved changes were not saved.")
