import math
def oil(name):
    print(f"\n--- {name} ---")
    U, Y = float(input("Viscosity at 40°C (cSt): ")), float(input("Viscosity at 100°C (cSt): "))
    L, H = float(input("L from VI table: ")), float(input("H from VI table: "))
    VI = (L - U) / (L - H) * 100 if U >= H else (10 ** (math.log10(H / U) / math.log10(Y)) - 1) / 0.00715 + 100
    flash, fire = float(input("Flash point (°C): ")), float(input("Fire point (°C): "))
    cloud, pour = float(input("Cloud point (°C): ")), float(input("Pour point (°C): "))
    print(f"Viscosity ratio: {U / Y:.2f}\nViscosity index: {VI:.2f}")
    print("Fire point is higher than flash point" if fire > flash else "Check data: fire point should be higher than flash point")
    print(f"Cloud point: {cloud} °C\nPour point: {pour} °C")
    return VI
A, B = oil("Oil A"), oil("Oil B")
print("\nBoth have equal VI" if A == B else f"\n{'Oil A' if A > B else 'Oil B'} has the higher viscosity index")
