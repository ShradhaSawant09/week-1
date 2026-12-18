#tip calculator 
bill= float(input("Bill amount:"))
tip_percent= float(input("Tip percentage:"))


tip = bill * tip_percent/ 100
total = bill + tip

print(f"tip: {tip:2F}")
print(f"Total: {total:2f}")