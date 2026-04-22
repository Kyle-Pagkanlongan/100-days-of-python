print("Welcome to the tip calculator.")
bill = input("What was the total bill? ")

x = float(bill)

tip = input("What percentage would you like to give? 10, 12 or 15? ")
y = float(tip) / 100
total = float(x) * y
tip_portion = float(x) + float(total)

split = input("How many people to split the bill? ")
n = float(tip_portion) / int(split)
print(f"Each person should pay: ${n:.2f}")
