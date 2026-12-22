amount = float(input("Payment amount (USD): "))
if amount > 1000:
    print("BLOCK")
elif amount > 100:
    print("ASK HUMAN")
else:
    print("APPROVE")
