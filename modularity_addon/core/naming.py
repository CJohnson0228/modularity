def build_name(part, x, y, z):
    x_cm = round(abs(x) * 100)
    y_cm = round(abs(y) * 100)
    z_cm = round(abs(z) * 100)
    return f"SM_{part}_{x_cm}_{y_cm}_{z_cm}"
