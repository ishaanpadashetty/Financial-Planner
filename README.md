<p align="center">
  <img src="assets/finplan-screenshot.png" alt="FinPlan Control Panel — AI-Based Personal Financial Planner" width="850" />
</p>

# FinPlan — AI-Based Personal Financial Planner

**FinPlan** is a Python personal finance desktop and CLI application that helps you track income and expenses, plan budgets and long-term financial goals, evaluate your financial health, and chat with an integrated finance assistant (**FinBot**).

---

## Key Features

### 1. Money Tracker
- **Add & Delete Transactions:** Record categorized income and expenses with notes.
- **View & Search:** Inspect all transactions with running totals (income, expense, balance) and search via keyword or regex.
- **Expense Summary:** Category-wise breakdown with share percentages, Needs vs. Wants split, and top expenses.
- **Persistent Local Storage:** Saves and loads transactions from a plain-text file (`FinPlan/data/transactions.txt` by default).

### 2. Financial Planners & Calculators
- **50/30/20 Budget Planner:** Allocates income into Needs (50%), Wants (30%), and Savings (20%) and compares against actual spending.
- **Savings Goal Planner:** Estimates months needed to reach a target and computes required monthly savings.
- **Loan EMI Calculator:** Calculates monthly EMI, total interest, and total payable amount.
- **SIP Investment Growth:** Projects year-by-year mutual fund SIP returns and wealth gained.
- **Income Tax Estimator:** Estimates taxable income and tax under the FY 2025–26 New Tax Regime (approximate).
- **Retirement Planner:** Estimates inflation-adjusted future monthly expenses and target retirement corpus.

### 3. AI Advisor & FinBot
- **Financial Health Check:** Rule-based advisor that evaluates savings rate, emergency fund coverage, EMI ratio, and needs ratio to generate a `0–100` score, grade, and actionable advice.
- **Investment Suggestion:** Recommends an Equity / Debt / Gold allocation based on age group and risk tolerance with a 10-year projection.
- **FinBot Chatbot:**
  - **Offline Mode (Default):** Works out of the box using keyword matching and regex-based EMI/SIP calculations.
  - **Online AI Mode (Optional):** Connects to Claude AI when `ANTHROPIC_API_KEY` is provided via environment variable.

---

## Project Structure

```text
.
├── assets/
│   └── finplan-screenshot.png    # Application GUI screenshot
├── FinPlan/
│   ├── data/
│   │   └── transactions.txt      # Sample monthly transaction data
│   ├── advisor.py                # Rule-based financial health & investment advisor
│   ├── chatbot.py                # FinBot (offline FAQ/calculators + optional Claude AI)
│   ├── finance_calc.py           # Core financial formulas (EMI, SIP, tax, retirement)
│   ├── gui.py                    # Tkinter desktop control panel
│   ├── main.py                   # Terminal menu interface
│   ├── tracker.py                # Transaction models & file persistence
│   └── README.md                 # Module & concept guide
├── Start FinPlan (console).bat   # Windows launcher for CLI mode
├── Start FinPlan (window).bat    # Windows launcher for GUI mode
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.10+ (uses standard library modules including `tkinter`, `math`, `re`, `random`, and `os`)
- Optional (only for online FinBot AI mode):
  ```bash
  pip install anthropic
  ```

### Running the Application

**Desktop GUI (Windows):**
Double-click `Start FinPlan (window).bat`, or run:
```bash
cd FinPlan
python gui.py
```

**Terminal / CLI Mode:**
Double-click `Start FinPlan (console).bat`, or run:
```bash
cd FinPlan
python main.py
```

### Enabling Online AI Mode (Optional)
FinBot works completely offline by default. To enable AI-powered responses, set your own API key in your environment (never commit API keys to the repository):

**PowerShell:**
```powershell
$env:ANTHROPIC_API_KEY="your-api-key-here"
python gui.py
```

**Command Prompt (CMD):**
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
python gui.py
```

---

## Disclaimer
- Income tax calculations follow approximate FY 2025–26 New Regime slabs for educational/estimation purposes only.
- SIP and asset allocation returns are assumed averages and are not guaranteed.
