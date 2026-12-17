orbitals = "1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p".split()
size = {"s": 2, "p": 6, "d": 10, "f": 14}
def find(z):
    used, block, period = {}, "", 0
    for orb in orbitals:
        if z > 0:
            used[orb] = min(z, size[orb[1]])
            z, block, period = z - used[orb], orb[1], max(period, int(orb[0]))
    valence = sum(used[o] for o in used if int(o[0]) == period)
    if block in ("d", "f"): valence += used.get(f"{period-1}d", 0)
    if block == "f": valence += used.get(f"{period-2}f", 0)
    config = " ".join(o + str(used[o]) for o in used)
    return config, period, block, valence
config, period, block, valence = find(int(input("Atomic number (1-118): ")))
print("Configuration:", config, "\nPeriod:", period, "\nBlock:", block, "\nValence electrons:", valence)
print("Type:", "Transition" if block == "d" else "Inner-transition" if block == "f" else "Representative")
for z, symbol in enumerate("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split(), 1):
    print(z, symbol, find(z)[0], "| Valence:", find(z)[3])
