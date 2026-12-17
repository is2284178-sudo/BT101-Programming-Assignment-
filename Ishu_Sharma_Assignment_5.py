# Assignment 5 - Electronic Configuration and Periodic Properties
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

elements = [
    "", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca"
]

orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
]

exceptions = {
    24: ("4s", "3d"), 29: ("4s", "3d"),
    41: ("5s", "4d"), 42: ("5s", "4d"),
    47: ("5s", "4d"), 79: ("6s", "5d")
}

def get_config(z):
    rem = z
    filled = {}
    last = "1s"
    for orb, cap in orbitals:
        if rem <= 0:
            break
        n = min(rem, cap)
        filled[orb] = n
        rem -= n
        last = orb

    if z in exceptions:
        a, b = exceptions[z]
        filled[a] -= 1
        filled[b] += 1

    order = {"s": 0, "p": 1, "d": 2, "f": 3}
    keys = sorted(filled.keys(), key=lambda x: (int(x[0]), order[x[1]]))
    cfg = " ".join([k + str(filled[k]) for k in keys if filled[k] > 0])
    period = max([int(k[0]) for k in keys])

    if z == 2:
        block = "s"
    elif (57 <= z <= 70) or (89 <= z <= 102):
        block = "f"
    else:
        block = last[1]

    if block == "s" or block == "p":
        valence = sum([filled[k] for k in keys if int(k[0]) == period])
    elif block == "d":
        valence = filled.get(str(period) + "s", 0) + filled.get(str(period - 1) + "d", 0)
    else:
        valence = filled.get(str(period) + "s", 0) + filled.get(str(period - 1) + "d", 0)

    if block == "d":
        etype = "Transition element"
    elif block == "f":
        etype = "Inner-transition element"
    else:
        etype = "Representative element"

    return cfg, period, block, valence, etype

print("Electronic Configuration Calculator")
z = int(input("Enter atomic number (1-118): "))

if 1 <= z <= 118:
    cfg, p, b, v, t = get_config(z)
    print("Configuration:", cfg)
    print("Period:", p)
    print("Block:", b + "-block")
    print("Valence electrons:", v)
    print("Type:", t)
else:
    print("Invalid atomic number.")

show = input("\nShow first 20 elements table? (y/n): ")
if show == "y" or show == "Y":
    print("\nZ   Symbol   Valence   Configuration")
    for i in range(1, 21):
        cfg, _, _, v, _ = get_config(i)
        print(f"{i:<4}{elements[i]:<9}{v:<10}{cfg}")
