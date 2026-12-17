V = float(input("Volume of water (L): "))
salts = {"Ca(HCO3)2": 162, "Mg(HCO3)2": 146, "CaCl2": 111, "CaSO4": 136, "MgCl2": 95, "MgSO4": 120}
# Convert each salt (mg/L) to its CaCO3 equivalent
c = {s: float(input(f"{s} (mg/L): ")) * 100 / m for s, m in salts.items()}
Mg_perm = c["MgCl2"] + c["MgSO4"]
lime = 0.74 * (c["Ca(HCO3)2"] + 2 * c["Mg(HCO3)2"] + Mg_perm) * V / 1e6
soda = 1.06 * (c["CaCl2"] + c["CaSO4"] + Mg_perm) * V / 1e6
print(f"Lime: {lime:.3f} kg\nSoda: {soda:.3f} kg\nTotal: {lime + soda:.3f} kg")

info = {"1": "Lime-Soda: Ca(OH)2 and Na2CO3 precipitate hardness. Advantages: cheap, suits large volumes.",
        "2": "Zeolite: zeolite swaps its Na+ for Ca2+/Mg2+. Advantages: compact, no sludge, regenerated with NaCl.",
        "3": "Ion Exchange: resins swap cations for H+ and anions for OH-. Advantages: very pure water, ~2 ppm hardness."}
while True:
    ch = input("\n1.Lime-Soda 2.Zeolite 3.Ion Exchange 4.Exit: ")
    if ch == "4":
        break
    print(info.get(ch, "Invalid choice"))
