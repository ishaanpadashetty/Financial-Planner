# advisor.py
# The "AI advisor". It studies the user's numbers and gives a score and advice
# using a set of rules (rule-based AI / expert system).
# CONCEPTS USED: chained and nested conditionals (Module 1), functions (Module 3),
#                tuples as keys in a dictionary (Module 3), random numbers (Module 3)

import random

TIPS = [
    "Pay yourself first: move savings on salary day, spend what is left.",
    "Keep at least 6 months of expenses as an emergency fund.",
    "Do not let total EMIs cross 30-40% of your monthly income.",
    "Start a SIP early. Time in the market matters more than timing.",
    "Track every expense for one month. You will find money leaks.",
    "Buy health insurance before you start investing.",
    "Avoid credit card debt. Interest can be 36-42% per year.",
    "Review your budget once every month.",
]


def tip_of_the_day():
    return random.choice(TIPS)                       # CONCEPT: random numbers


def financial_health(income, expense, needs, savings, monthly_emi):
    score = 0
    advice = []
    if income == 0:
        return 0, "No data", ["Please add your income first."]

    savings_rate = (income - expense) / income * 100
    if savings_rate >= 20:                           # CONCEPT: chained conditionals
        score = score + 30
    elif savings_rate >= 10:
        score = score + 15
        # CONCEPT: format operator
        advice.append("Savings are %.1f%%. Try to reach 20%%." % savings_rate)
    else:
        advice.append("Savings are only %.1f%%. Cut down on wants." % savings_rate)

    if expense > 0:
        months_covered = savings / expense
    else:
        months_covered = 0
    if months_covered >= 6:
        score = score + 25
    elif months_covered >= 3:
        score = score + 15
        advice.append("Emergency fund covers %.1f months. Build it to 6 months."
                      % months_covered)
    else:
        advice.append("Emergency fund is weak (%.1f months). Make this your first goal."
                      % months_covered)

    emi_ratio = monthly_emi / income * 100
    if emi_ratio <= 30:
        score = score + 25
    elif emi_ratio <= 40:
        score = score + 10
        advice.append("EMIs take %.0f%% of income. Avoid new loans." % emi_ratio)
    else:
        advice.append("EMIs take %.0f%% of income. This is risky. Prepay costly loans first."
                      % emi_ratio)

    needs_ratio = needs / income * 100
    if needs_ratio <= 50:
        score = score + 20
    elif needs_ratio <= 60:
        score = score + 10
        advice.append("Needs are %.0f%% of income. Keep them under 50%%." % needs_ratio)
    else:
        advice.append("Needs are %.0f%% of income. Look for cheaper rent or bills."
                      % needs_ratio)

    if score >= 80:
        grade = "Excellent"
    elif score >= 60:
        grade = "Good"
    elif score >= 40:
        grade = "Average"
    else:
        grade = "Poor"
    if len(advice) == 0:
        advice.append("Great job! Keep investing regularly.")
    return score, grade, advice


def age_group(age):
    if age < 35:
        return "young"
    elif age < 55:
        return "middle"
    else:
        return "senior"


def risk_level(points):
    if points >= 3:
        return "high"
    elif points == 2:
        return "medium"
    else:
        return "low"


# CONCEPT: tuples used as keys in a dictionary
# (age group, risk) -> (equity %, debt %, gold %)
ALLOCATION = {
    ("young", "high"): (70, 20, 10),
    ("young", "medium"): (60, 30, 10),
    ("young", "low"): (40, 50, 10),
    ("middle", "high"): (60, 30, 10),
    ("middle", "medium"): (50, 40, 10),
    ("middle", "low"): (30, 60, 10),
    ("senior", "high"): (40, 50, 10),
    ("senior", "medium"): (30, 60, 10),
    ("senior", "low"): (20, 70, 10),
}

EXPECTED_RETURN = {"Equity": 12, "Debt": 7, "Gold": 8}   # average yearly return %


def investment_plan(age, risk_points):
    group = age_group(age)
    risk = risk_level(risk_points)
    equity, debt, gold = ALLOCATION[(group, risk)]   # CONCEPT: tuple assignment
    return group, risk, {"Equity": equity, "Debt": debt, "Gold": gold}
