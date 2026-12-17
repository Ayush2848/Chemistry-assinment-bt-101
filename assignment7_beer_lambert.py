# Beer-Lambert law: A = epsilon * c * l
A = float(input("Enter absorbance (A): "))
epsilon = float(input("Enter molar absorptivity (L/mol/cm): "))
l = float(input("Enter path length (cm): "))
if A >= 0 and epsilon > 0 and l > 0:
    c = A / (epsilon * l)  # concentration in mol/L
    print(f"Concentration: {c:.4e} mol/L")
else:
    print("Absorbance cannot be negative; other values must be greater than zero")
