"""
Income Tax Calculator — India new-regime income tax (FY 2024-25 slabs, sample/educational).
Stdlib only. Run: python3 income_tax_calculator.py [--interactive]
"""
import argparse

# New regime slabs FY 2024-25 (Rs): (upper limit, rate)
SLABS = [(300000, 0.0), (700000, 0.05), (1000000, 0.10), (1200000, 0.15), (1500000, 0.20), (float("inf"), 0.30)]
STANDARD_DEDUCTION = 75000
REBATE_LIMIT = 700000  # taxable income up to 7 lakh: no tax under sec 87A

def calculate_tax(annual_income):
    taxable = max(0, annual_income - STANDARD_DEDUCTION)
    tax, prev = 0.0, 0
    for limit, rate in SLABS:
        if taxable <= prev: break
        tax += (min(taxable, limit) - prev) * rate
        prev = limit
    if taxable <= REBATE_LIMIT:
        tax = 0.0
    cess = tax * 0.04
    return taxable, tax, cess, tax + cess

def demo():
    print("=== Income Tax Calculator (India, New Regime FY 2024-25) ===")
    print("Note: educational tool — slabs may change; verify with official sources.\n")
    for income in (600000, 1000000, 1500000, 2500000):
        taxable, tax, cess, total = calculate_tax(income)
        eff = total / income * 100 if income else 0
        print(f"Income Rs {income:>10,} | Taxable Rs {taxable:>10,.0f} | Tax Rs {tax:>9,.0f} + Cess Rs {cess:>7,.0f} = Rs {total:>10,.0f} ({eff:.1f}% effective)")

def interactive():
    income = float(input("Annual income (Rs): "))
    taxable, tax, cess, total = calculate_tax(income)
    print(f"\nTaxable income (after Rs 75,000 standard deduction): Rs {taxable:,.2f}")
    print(f"Tax: Rs {tax:,.2f} | Health & Education Cess (4%): Rs {cess:,.2f}")
    print(f"Total tax payable: Rs {total:,.2f} | Take-home: Rs {income-total:,.2f}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--interactive", action="store_true"); a = ap.parse_args()
    interactive() if a.interactive else demo()
