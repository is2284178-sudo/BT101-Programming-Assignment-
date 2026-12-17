# Assignment 8 - IR Functional Group Identification
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

print("IR Functional Group Identifier")

peak = float(input("Enter IR peak value (cm^-1): "))

ranges = {
    "O-H (Alcohol/Phenol)": (3200, 3600),
    "N-H (Amine/Amide)": (3300, 3500),
    "C-H (Alkane)": (2850, 3000),
    "C≡N (Nitrile)": (2210, 2260),
    "C=O (Carbonyl)": (1650, 1750),
    "C=C (Alkene)": (1600, 1680),
    "C-O (Alcohol/Ether/Ester)": (1050, 1300)
}

found = False
for group, (low, high) in ranges.items():
    if low <= peak <= high:
        print("Probable functional group:", group)
        found = True

if not found:
    print("No major group matched (Fingerprint region).")
