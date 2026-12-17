# Assignment 7 - Beer-Lambert Law Calculator
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

print("Beer-Lambert Law Calculator")

A = float(input("Enter Absorbance (A): "))
eps = float(input("Enter Molar Absorptivity (epsilon): "))
l = float(input("Enter Path Length (cm): "))

c = A / (eps * l)
T = (10 ** (-A)) * 100

print("Concentration (c):", round(c, 5), "mol/L")
print("Transmittance (%T):", round(T, 2), "%")
