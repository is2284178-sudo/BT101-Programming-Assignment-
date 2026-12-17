# Assignment 6 - Wavelength to Frequency and Wavenumber
# Name: Ishu Sharma
# Branch: CSE-A
# Subject: Engineering Chemistry (BT-101)

print("IR Wavelength Converter")

lam_um = float(input("Enter wavelength in micrometres: "))

c = 3e8
lam_m = lam_um * 1e-6

freq = c / lam_m
wavenumber = 10000 / lam_um

print("Frequency:", f"{freq:.4e}", "Hz")
print("Wavenumber:", round(wavenumber, 2), "cm^-1")

if wavenumber > 4000:
    print("Region: Near-IR")
elif wavenumber >= 400:
    print("Region: Mid-IR")
else:
    print("Region: Far-IR")
