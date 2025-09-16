import math
print("{:<10} {:<15} {:<15} {:<15}".format("Angle", "sin", "cos","tan"))
print("-" * 55)
for angle in range(0, 361, 30):
    rad = math.radians(angle)
    sin_val = round(math.sin(rad), 4)
    cos_val = round(math.cos(rad), 4)
    try:
        tan_val = round(math.tan(rad), 4)
    except:
        tan_val = "undefined"
if abs(cos_val) < 1e-10:
    tan_val = "undefined"
print("{:<10} {:<15} {:<15} {:<15}".format(angle, sin_val, cos_val, tan_val))