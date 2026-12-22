# finance_calc.py
# All the money formulas of the project are kept here.
# CONCEPTS USED: Functions (Module 3), math module (Module 3), loops (Module 1),
#                if/elif/else (Module 1), lists and tuples (Module 2 and 3)

import math


def money(amount):
    # CONCEPT: Fruitful function, format with f-string
    return f"Rs. {amount:,.2f}"


def calculate_emi(principal, annual_rate, years):
    # EMI = P x r x (1+r)^n / ((1+r)^n - 1)
    r = annual_rate / 12 / 100
    n = years * 12
    if r == 0:
        emi = principal / n
    else:
        # CONCEPT: math.pow
        emi = principal * r * math.pow(1 + r, n) / (math.pow(1 + r, n) - 1)
    total_paid = emi * n
    total_interest = total_paid - principal
    return emi, total_paid, total_interest          # CONCEPT: returning a tuple


def compound_interest(principal, annual_rate, years):
    # A = P x (1 + r/100)^t
    amount = principal * math.pow(1 + annual_rate / 100, years)
    return amount, amount - principal


def sip_growth(monthly_amount, annual_rate, years):
    # SIP = invest same amount every month. Value grows every month.
    r = annual_rate / 12 / 100
    value = 0
    table = []                                       # CONCEPT: list of tuples
    for month in range(1, years * 12 + 1):           # CONCEPT: definite loop using for
        value = (value + monthly_amount) * (1 + r)
        if month % 12 == 0:                          # CONCEPT: modulus operator
            invested = monthly_amount * month
            table.append((month // 12, invested, value))
    return table


def months_to_reach_goal(goal, current_savings, monthly_saving):
    if monthly_saving <= 0:
        return -1
    months = 0
    saved = current_savings
    # CONCEPT: while loop, updating variables
    while saved < goal:
        saved = saved + monthly_saving
        months = months + 1
    return months


def monthly_saving_needed(goal, current_savings, months):
    remaining = goal - current_savings
    if remaining <= 0:
        return 0
    return math.ceil(remaining / months)             # CONCEPT: math.ceil


# CONCEPT: list of tuples -> (upper limit of slab, tax rate %)
# New tax regime slabs, FY 2025-26 (for estimate only)
TAX_SLABS = [(400000, 0), (800000, 5), (1200000, 10),
             (1600000, 15), (2000000, 20), (2400000, 25)]


def calculate_income_tax(annual_income):
    taxable = annual_income - 75000                  # standard deduction for salaried
    if taxable <= 1200000:                           # rebate: no tax up to 12 lakh
        return 0, max(taxable, 0)
    tax = 0
    lower = 0
    for upper, rate in TAX_SLABS:                    # CONCEPT: tuple assignment in loop
        if taxable > lower:
            amount_in_slab = min(taxable, upper) - lower
            tax = tax + amount_in_slab * rate / 100
        lower = upper
    if taxable > 2400000:
        tax = tax + (taxable - 2400000) * 30 / 100
    tax = tax + tax * 4 / 100                        # 4% health and education cess
    return tax, taxable


def emergency_fund_needed(monthly_expense):
    return monthly_expense * 6                       # experts suggest 6 months of expenses


def future_cost(today_cost, inflation_rate, years):
    # price of something after inflation
    return today_cost * math.pow(1 + inflation_rate / 100, years)


def retirement_corpus(current_age, retire_age, monthly_expense_today, inflation=6):
    years_left = retire_age - current_age
    monthly_expense_then = future_cost(monthly_expense_today, inflation, years_left)
    corpus = monthly_expense_then * 12 * 25          # "25 times yearly expense" thumb rule
    return years_left, monthly_expense_then, corpus


def budget_50_30_20(income):
    # CONCEPT: dictionary
    return {"Needs (50%)": income * 0.50,
            "Wants (30%)": income * 0.30,
            "Savings (20%)": income * 0.20}
