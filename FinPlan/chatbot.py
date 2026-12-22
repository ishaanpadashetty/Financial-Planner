# chatbot.py
# FinBot - a small chatbot that answers money questions.
# Mode 1 (offline): keyword + regex based answers. Works without internet.
# Mode 2 (online) : if an API key is set, the question is sent to Claude AI.
# CONCEPTS USED: dictionaries (Module 3), regular expressions (Module 5),
#                string methods (Module 2), while loop and break (Module 1),
#                try and except (Module 1)

import os
import re
import finance_calc as fc

# CONCEPT: dictionary of keyword -> answer
FAQ = {
    "sip": "SIP (Systematic Investment Plan) means investing a fixed amount in a mutual fund "
           "every month. Try: 'sip 5000 12 10' (amount, return %, years).",
    "emi": "EMI is the fixed monthly payment for a loan. It has interest + part of the loan. "
           "Try: 'emi 500000 9 5' (loan, rate %, years).",
    "emergency": "An emergency fund is money kept aside for job loss or medical needs. "
                 "Keep 6 months of expenses in a savings account or liquid fund.",
    "budget": "Use the 50/30/20 rule: 50% for needs, 30% for wants, 20% for savings.",
    "tax": "Under the new tax regime there is no tax up to Rs. 12 lakh taxable income "
           "(after rebate). Use menu option 11 for an estimate.",
    "insurance": "Take term life insurance (about 10-15 times yearly income) "
                 "and health insurance before investing.",
    "credit": "Pay the full credit card bill every month. "
              "Unpaid amounts charge about 3-3.5% interest per month.",
    "stock": "Stocks are high risk and high return. "
             "Beginners can start with index funds through SIP.",
    "fd": "Fixed Deposit (FD) is a safe bank investment with fixed interest, "
          "usually 6-7.5% per year.",
    "inflation": "Inflation means prices go up every year (about 5-6% in India). "
                 "Your savings must grow faster than inflation.",
    "save": "Save first, spend later. Move at least 20% of income to savings on salary day.",
    "invest": "Start with an emergency fund, then insurance, then SIPs in index funds. "
              "Use menu option 14 for a plan.",
    "gold": "Gold protects against inflation. Keep it to 5-10% of your investments. "
            "Gold ETFs or SGBs are easy options.",
    "loan": "Before taking a loan, keep total EMIs under 30-40% of income. "
            "Prepay high-interest loans first.",
}

API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")   # set this to turn on online AI mode
SYSTEM_PROMPT = ("You are FinBot, a friendly personal finance guide for Indian students "
                 "and young earners. Answer in 3 to 5 short simple sentences. "
                 "Use Rupees. Do not recommend specific stocks.")


def offline_reply(question):
    q = question.lower()
    numbers = re.findall(r"[0-9]+\.?[0-9]*", q)    # CONCEPT: regex to extract numbers

    if "emi" in q and len(numbers) >= 3:
        loan = float(numbers[0])
        rate = float(numbers[1])
        years = int(float(numbers[2]))
        emi, total, interest = fc.calculate_emi(loan, rate, years)
        return f"Monthly EMI = {fc.money(emi)}. Total interest = {fc.money(interest)}."

    if "sip" in q and len(numbers) >= 3:
        amount = float(numbers[0])
        rate = float(numbers[1])
        years = int(float(numbers[2]))
        table = fc.sip_growth(amount, rate, years)
        year, invested, value = table[-1]
        return (f"You invest {fc.money(invested)}. "
                f"After {year} years it can grow to about {fc.money(value)}.")

    for keyword in FAQ:                              # CONCEPT: looping through a dictionary
        if keyword in q:
            return FAQ[keyword]
    return "Sorry, I did not understand. Ask about: " + ", ".join(FAQ.keys())


def online_reply(history):
    # official Claude SDK (pip install anthropic)
    import anthropic
    client = anthropic.Anthropic(api_key=API_KEY)
    response = client.beta.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=history,
        output_config={"effort": "low"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        return "Sorry, I cannot help with that question."
    answer = ""
    for block in response.content:
        if block.type == "text":
            answer = answer + block.text
    return answer


def get_reply(question, history):
    # history = list of past messages, needed by the online AI
    if API_KEY == "":
        return offline_reply(question)               # no key -> offline mode
    history.append({"role": "user", "content": question})
    try:
        answer = online_reply(history)               # key present -> ask Claude AI
        history.append({"role": "assistant", "content": answer})
        return answer
    except Exception as error:                       # CONCEPT: catching exceptions
        history.pop()
        return "(AI server not reachable: " + type(error).__name__ + ") " + offline_reply(question)


def start_chat():
    print("\nFinBot: Hi! Ask me any money question. Type 'bye' to go back.")
    if API_KEY == "":
        print("FinBot: (offline mode - set ANTHROPIC_API_KEY to use online AI)")
    history = []                                     # list of past messages for the AI
    while True:
        question = input("You: ").strip()
        if question == "":
            continue
        if question.lower() in ["bye", "exit", "quit"]:
            print("FinBot: Bye! Spend wisely.")
            break                                    # CONCEPT: break
        answer = get_reply(question, history)
        print("FinBot:", answer)
