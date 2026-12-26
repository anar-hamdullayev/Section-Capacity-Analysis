"""Moment capacity of a singly reinforced rectangular RC section (EN 1992-1-1)."""
import math

ES = 200_000     # MPa
EPS_CU = 0.0035  # valid for fck <= 50 MPa


def analyse(b, h, cover, stirrup, n_bars, bar_dia, fck, fyk):
    """Dimensions in mm, strengths in MPa."""
    if not 12 <= fck <= 50:
        raise ValueError("fck must be between 12 and 50 MPa")
    d = h - cover - stirrup - bar_dia / 2
    if d <= 0:
        raise ValueError("cover and bars do not fit in the section")
    area = n_bars * math.pi * bar_dia ** 2 / 4
    fcd = 0.85 * fck / 1.5
    fyd = fyk / 1.15
    x = area * fyd / (0.8 * b * fcd)
    if x >= d or EPS_CU * (d - x) / x < fyd / ES:
        raise ValueError("over-reinforced: steel does not yield, reduce As or enlarge the section")
    m_rd = area * fyd * (d - 0.4 * x) / 1e6
    fctm = 0.30 * fck ** (2 / 3)
    as_min = max(0.26 * fctm / fyk, 0.0013) * b * d
    warnings = []
    if area < as_min:
        warnings.append(f"As is below the minimum {as_min:.0f} mm2")
    if area > 0.04 * b * h:
        warnings.append("As exceeds 4% of the concrete area")
    if x / d > 0.45:
        warnings.append("x/d > 0.45: limited ductility")
    return {"d": d, "As": area, "x": x, "MRd": m_rd, "warnings": warnings}


def ask(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 < value < float("inf"):
            return value
        print("Value must be positive.")


def main():
    print("RC SECTION CAPACITY (Eurocode 2)\n")
    b = ask("Width b (mm): ")
    h = ask("Overall depth h (mm): ")
    cover = ask("Cover to stirrup (mm): ")
    stirrup = ask("Stirrup diameter (mm): ")
    n = ask("Number of tension bars: ")
    dia = ask("Bar diameter (mm): ")
    fck = ask("Concrete fck (MPa): ")
    fyk = ask("Steel fyk (MPa): ")
    m_ed = ask("Design moment MEd (kNm): ")
    try:
        r = analyse(b, h, cover, stirrup, n, dia, fck, fyk)
    except ValueError as error:
        print(f"\nCannot analyse: {error}")
        return
    print(f"\nEffective depth d:   {r['d']:.0f} mm")
    print(f"Steel area As:       {r['As']:.0f} mm2")
    print(f"Neutral axis x:      {r['x']:.1f} mm")
    print(f"Capacity MRd:        {r['MRd']:.2f} kNm")
    print(f"MEd / MRd = {m_ed / r['MRd']:.2f} -> {'OK' if m_ed <= r['MRd'] else 'NOT OK'} (bending)")
    for warning in r["warnings"]:
        print(f"Warning: {warning}")


if __name__ == "__main__":
    main()
