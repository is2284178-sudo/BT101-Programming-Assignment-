# Assignment 2 - Lime-Soda Water Softening
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

print("Lime-Soda Requirement Calculator")

vol = float(input("Enter volume of water (in Litres): "))
ca_hco3 = float(input("Enter Ca(HCO3)2 (mg/L): "))
mg_hco3 = float(input("Enter Mg(HCO3)2 (mg/L): "))
ca_so4 = float(input("Enter CaSO4 (mg/L): "))
mg_cl2 = float(input("Enter MgCl2 (mg/L): "))
mg_so4 = float(input("Enter MgSO4 (mg/L): "))

lime_pur = float(input("Enter lime purity % (enter 100 if pure): "))
soda_pur = float(input("Enter soda purity % (enter 100 if pure): "))

# converting into CaCO3 equivalents
eq1 = ca_hco3 * (100 / 162)
eq2 = mg_hco3 * (100 / 146)
eq3 = ca_so4 * (100 / 136)
eq4 = mg_cl2 * (100 / 95)
eq5 = mg_so4 * (100 / 120)

lime_eq = eq1 + 2 * eq2 + eq4 + eq5
soda_eq = eq3 + eq4 + eq5

lime = (74 / 100) * lime_eq * (vol / 1000000) * (100 / lime_pur)
soda = (106 / 100) * soda_eq * (vol / 1000000) * (100 / soda_pur)
total = lime + soda

print("Lime required:", round(lime, 4), "kg")
print("Soda required:", round(soda, 4), "kg")
print("Total chemicals:", round(total, 4), "kg")

# menu for softening methods
print("\nWater Softening Methods:")
print("1. Lime-Soda Process")
print("2. Zeolite Process")
print("3. Ion Exchange Process")
ch = input("Enter choice (1/2/3) to see details, or press Enter to skip: ")

if ch == "1":
    print("Lime-Soda: Uses Ca(OH)2 and Na2CO3 to precipitate hardness salts. Cheap for large quantity water.")
elif ch == "2":
    print("Zeolite: Uses sodium zeolite (Na2Z) to exchange Ca2+/Mg2+ with Na+. No sludge, compact plant.")
elif ch == "3":
    print("Ion Exchange: Uses H+ cation and OH- anion resins. Removes all ions, best for high pressure boilers.")
