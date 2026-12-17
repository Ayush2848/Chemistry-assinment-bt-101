# IR functional group identification: (low, high) wavenumber in cm^-1
groups = {(1650, 1750): "C=O", (3200, 3600): "O-H", (2850, 3000): "C-H",
          (3300, 3500): "N-H", (2210, 2260): "C≡N", (1620, 1680): "C=C"}
while True:
    choice = input("\n1. Identify peak  2. Show ranges  3. Exit: ")
    if choice == "1":
        peak = float(input("IR peak (cm^-1): "))
        found = [name for (low, high), name in groups.items() if low <= peak <= high]
        print("Probable group:", " or ".join(found) if found else "Not in the table")
    elif choice == "2":
        for (low, high), name in groups.items(): print(f"{low}-{high}: {name}")
    elif choice == "3": break
    else: print("Invalid choice")
