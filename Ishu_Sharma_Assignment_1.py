# Assignment 1 - Water Hardness Calculation
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

print("Water Hardness Calculator")

S = float(input("Enter volume of water sample (mL): "))
V = float(input("Enter volume of EDTA used (mL): "))
M = float(input("Enter molarity of EDTA: "))

hardness = (V * M * 100000) / S
print("Total hardness =", round(hardness, 2), "ppm (mg/L as CaCO3)")

if hardness < 60:
    print("Category: Soft water")
elif hardness < 120:
    print("Category: Moderately hard water")
elif hardness <= 180:
    print("Category: Hard water")
else:
    print("Category: Very hard water")

# temporary and permanent hardness percentage
ans = input("Do you want to calculate temp and perm hardness %? (y/n): ")
if ans == "y" or ans == "Y":
    temp = float(input("Enter temporary hardness (ppm): "))
    perm = float(input("Enter permanent hardness (ppm): "))
    total = temp + perm
    if total > 0:
        print("Temporary hardness % =", round((temp / total) * 100, 2), "%")
        print("Permanent hardness % =", round((perm / total) * 100, 2), "%")
    else:
        print("Total hardness cannot be zero.")
