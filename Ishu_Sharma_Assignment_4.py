# Assignment 4 - Polymer Classification and Identification
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

polymers = {
    "pvc": ["Thermoplastic", "No", "Vinyl chloride", "Water and chemical resistant, flame retardant", "Pipes, cables, flooring"],
    "pmma": ["Thermoplastic", "No", "Methyl methacrylate", "Transparent, strong, lightweight", "Aircraft windows, lenses, signboards"],
    "teflon": ["Thermoplastic", "No", "Tetrafluoroethylene", "Non-stick, heat and chemical resistant", "Cookware coating, gaskets, seals"],
    "nylon-6": ["Thermoplastic", "No", "Caprolactam", "High strength, elastic, tough", "Ropes, tire cords, carpets"],
    "nylon-6,6": ["Thermoplastic", "No", "Hexamethylenediamine + Adipic acid", "High melting point, abrasion resistant", "Parachutes, gears, bristles"],
    "polyester": ["Thermoplastic", "No", "Ethylene glycol + Terephthalic acid", "Strong, wrinkle resistant", "Bottles, clothes, packaging"],
    "phenol-formaldehyde resin": ["Thermosetting", "No", "Phenol + Formaldehyde", "Hard, heat resistant, good insulator", "Switches, plugs, handles"],
    "urea-formaldehyde resin": ["Thermosetting", "No", "Urea + Formaldehyde", "Hard, scratch resistant", "Plywood glue, tableware"],
    "buna-n": ["Elastomer", "No", "1,3-Butadiene + Acrylonitrile", "Oil and fuel resistant", "Fuel hoses, oil seals, gloves"],
    "buna-s": ["Elastomer", "No", "1,3-Butadiene + Styrene", "Strong, wear resistant", "Tyres, shoe soles, belts"],
    # biodegradable polymers
    "phbv": ["Thermoplastic (Biodegradable)", "Yes", "3-Hydroxybutyric + 3-Hydroxyvaleric acid", "Biodegradable, non-toxic", "Drug capsules, packaging"],
    "pla": ["Thermoplastic (Biodegradable)", "Yes", "Lactic acid", "Compostable, plant based", "3D printing, food containers"],
    "pga": ["Thermoplastic (Biodegradable)", "Yes", "Glycolic acid", "Absorbable in body, strong", "Surgical sutures"],
    "nylon-2-nylon-6": ["Thermoplastic (Biodegradable)", "Yes", "Glycine + Aminocaproic acid", "Biodegradable polyamide", "Medical threads"]
}

print("Polymer Identification System")
print("Options: PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Phenol-formaldehyde resin, Urea-formaldehyde resin, Buna-N, Buna-S, PHBV, PLA, PGA, Nylon-2-nylon-6")

name = input("\nEnter polymer name: ").strip().lower()

if name in polymers:
    data = polymers[name]
    print("Type:", data[0])
    print("Biodegradable:", data[1])
    print("Monomer(s):", data[2])
    print("Properties:", data[3])
    print("Applications:", data[4])
else:
    print("Polymer not found in list.")
