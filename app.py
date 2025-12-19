print("WELCOME TO SMART INVESTMENT GUIDE")
print("----------------------------------")

age = int(input("Enter your age: "))
monthly_income = int(input("Enter your monthly income (₹): "))
risk = input("What is your risk appetite? (low / medium / high): ").lower()

print("\nINVESTMENT SUGGESTION")
print("---------------------")

if age < 30:
    if risk == "low":
        print("• 40% Fixed Deposit")
        print("• 40% Mutual Fund (Large Cap)")
        print("• 20% Gold (ETF or Sovereign Gold Bonds)")
    elif risk == "medium":
        print("• 60% Mutual Fund (Index / Large Cap)")
        print("• 20% Debt Fund")
        print("• 20% Gold")
    elif risk == "high":
        print("• 70% Equity Mutual Funds")
        print("• 20% Mid/Small Cap Funds")
        print("• 10% Gold")

elif age >= 30 and age < 50:
    if risk == "low":
        print("• 50% Fixed Deposit / PPF")
        print("• 30% Mutual Funds")
        print("• 20% Gold")
    elif risk == "medium":
        print("• 50% Equity Mutual Funds")
        print("• 30% Debt Funds")
        print("• 20% Gold")
    elif risk == "high":
        print("• 60% Equity Mutual Funds")
        print("• 30% Mid/Small Cap Funds")
        print("• 10% Gold")

else:  # age 50+
    print("• 60% Fixed Deposit / Senior Citizen Schemes")
    print("• 25% Debt Mutual Funds")
    print("• 15% Gold")

print("\nIMPORTANT TIP:")
print("Start SIP, invest regularly, and review once a year.")
