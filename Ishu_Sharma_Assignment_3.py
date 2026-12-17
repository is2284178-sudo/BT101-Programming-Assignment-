# Assignment 3 - Lubricant Property Calculator
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

import math

# ASTM D2270 table values: (Y at 100C, L at 40C, H at 40C)
table = [
    (2.0, 7.994, 6.394), (4.0, 26.82, 17.85), (6.0, 57.22, 33.48),
    (8.0, 102.7, 53.88), (8.5, 116.8, 59.7), (9.0, 131.8, 66.03),
    (10.0, 165.7, 82.9), (11.0, 201.9, 97.2), (12.0, 241.9, 112.7),
    (14.0, 333.9, 146.4), (16.0, 441.5, 183.8), (18.0, 564.9, 224.7),
    (20.0, 704.2, 269.0), (30.0, 1647.0, 540.0), (50.0, 4782.0, 1313.0)
]

def get_L_H(y):
    if y <= 2.0:
        return 7.994, 6.394
    if y >= 50.0:
        return 4782.0, 1313.0
    for i in range(len(table) - 1):
        y1, l1, h1 = table[i]
        y2, l2, h2 = table[i + 1]
        if y1 <= y <= y2:
            t = (y - y1) / (y2 - y1)
            return l1 + t * (l2 - l1), h1 + t * (h2 - h1)
    return 116.8, 59.7

def calc_vi(u, y):
    L, H = get_L_H(y)
    if u >= H:
        vi = ((L - u) / (L - H)) * 100
    else:
        n = (math.log10(H) - math.log10(u)) / math.log10(y)
        vi = ((10 ** n - 1) / 0.00715) + 100
    return round(vi)

print("Lubricant Property Calculator")
u1 = float(input("Enter viscosity at 40 C (cSt): "))
y1 = float(input("Enter viscosity at 100 C (cSt): "))
flash = float(input("Enter flash point (C): "))
fire = float(input("Enter fire point (C): "))
cloud = float(input("Enter cloud point (C): "))
pour = float(input("Enter pour point (C): "))

ratio = u1 / y1
vi1 = calc_vi(u1, y1)

print("\nViscosity ratio (U/Y):", round(ratio, 2))
print("Viscosity Index (VI):", vi1)

if fire > flash:
    print("Flash & Fire point check: Valid (fire point is higher)")
else:
    print("Flash & Fire point check: Invalid (fire point should be higher)")

print("Cloud point:", cloud, "C")
print("Pour point:", pour, "C")

# comparing two oils
cmp = input("\nCompare with another lubricant? (y/n): ")
if cmp == "y" or cmp == "Y":
    u2 = float(input("Enter 2nd oil viscosity at 40 C: "))
    y2 = float(input("Enter 2nd oil viscosity at 100 C: "))
    vi2 = calc_vi(u2, y2)
    print("2nd oil Viscosity Index:", vi2)
    if vi1 > vi2:
        print("First lubricant has higher VI.")
    elif vi2 > vi1:
        print("Second lubricant has higher VI.")
    else:
        print("Both have same VI.")
