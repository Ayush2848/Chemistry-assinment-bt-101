T, S, E = "Thermoplastic", "Thermosetting", "Elastomer (thermosetting when vulcanised)"
P = {"pvc": (T, "Vinyl chloride", "Rigid, insulating", "Pipes, cables"), "pmma": (T, "Methyl methacrylate", "Transparent, light", "Lenses, windows"),
     "teflon": (T, "Tetrafluoroethylene", "Heat resistant, low friction", "Non-stick coatings, seals"), "nylon6": (T, "Caprolactam", "Strong, tough", "Gears, fibres"),
     "nylon66": (T, "Hexamethylenediamine + adipic acid", "High strength, high melting", "Tyre cords, ropes"), "polyester": (T, "Ethylene glycol + terephthalic acid (PET)", "Strong, crease resistant", "Bottles, fibres"),
     "phenolformaldehyde": (S, "Phenol + formaldehyde", "Hard, insulating", "Switches, plugs"), "ureaformaldehyde": (S, "Urea + formaldehyde", "Hard, rigid", "Plywood adhesive, fittings"),
     "bunan": (E, "Butadiene + acrylonitrile", "Oil resistant", "Fuel hoses, gaskets"), "bunas": (E, "Butadiene + styrene", "Abrasion resistant", "Tyres, footwear")}
B = {"pla": (T, "Lactic acid", "Compostable industrially", "Packaging, sutures"), "phbv": (T, "3-Hydroxybutanoic + 3-hydroxypentanoic acid", "Microbially degradable", "Packaging, implants"),
     "nylon2nylon6": (T, "Glycine + 6-aminohexanoic acid", "Biodegradable polyamide", "Biomedical materials")}
while (ch := input("\n1.Identify 2.List biodegradable 3.Exit: ")) != "3":
    if ch == "1":
        name = input("Polymer name: ").lower().replace(" ", "").replace("-", "").replace(",", "").replace("resin", "")
        data = {**P, **B}.get(name)
        print("Type: {}\nMonomer(s): {}\nProperties: {}\nApplications: {}".format(*data) if data else "Polymer not found")
        if data: print("Biodegradable:", "Yes" if name in B else "No (not readily)")
    else:
        print(*B if ch == "2" else ["Invalid choice"], sep="\n")
