# Total hardness from EDTA titration
S = float(input("Volume of water sample (mL): "))
V = float(input("Volume of EDTA consumed (mL): "))
M = float(input("Molarity of EDTA (mol/L): "))
H = V * M * 100000 / S
category = "Soft" if H <= 60 else "Moderately Hard" if H <= 120 else "Hard" if H <= 180 else "Very Hard"
print(f"Total Hardness: {H:.2f} mg/L as CaCO3\nCategory: {category}")

# Additional task: temporary and permanent hardness percentages
T = float(input("\nTemporary hardness (mg/L): "))
P = float(input("Permanent hardness (mg/L): "))
total = T + P
print(f"Temporary: {T / total * 100:.2f}%\nPermanent: {P / total * 100:.2f}%")
