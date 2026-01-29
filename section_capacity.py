import math

class RCCalculator:
    def __init__(self, width, effective_depth, fck, fyk):
        """
        Initialize RC section parameters.
        :param width: b (mm)
        :param effective_depth: d (mm)
        :param fck: Concrete characteristic strength (MPa)
        :param fyk: Steel yield strength (MPa)
        """
        self.b = width
        self.d = effective_depth
        self.fck = fck
        self.fyk = fyk
        self.gamma_c = 1.5  # Material factor for concrete (Eurocode)
        self.gamma_s = 1.15 # Material factor for steel (Eurocode)

    def calculate_moment_capacity(self, area_steel_mm2):
        """
        Calculates the ultimate moment resistance (Mrd).
        Based on Eurocode 2 or ACI simplified stress block.
        """
        # Design strengths
        fcd = 0.85 * self.fck / self.gamma_c
        fyd = self.fyk / self.gamma_s

        # 1. Calculate depth of neutral axis (x)
        # Tension = Compression -> As * fyd = 0.8 * x * b * fcd
        # x = (As * fyd) / (0.8 * b * fcd)
        x = (area_steel_mm2 * fyd) / (0.8 * self.b * fcd)

        # 2. Lever arm (z) = d - 0.4x
        z = self.d - (0.4 * x)

        # 3. Moment capacity (Mrd) = As * fyd * z
        m_rd = area_steel_mm2 * fyd * z / 1e6  # Convert Nmm to kNm
        
        return m_rd, x

def main():
    print("--- RC SECTION CAPACITY CALCULATOR ---")
    
    # Inputs
    b = float(input("Enter Section Width (b) in mm: "))
    d = float(input("Enter Effective Depth (d) in mm: "))
    fck = float(input("Enter Concrete Strength (fck) in MPa: "))
    fyk = float(input("Enter Steel Yield Strength (fyk) in MPa: "))
    as_prov = float(input("Enter Area of Provided Steel (As) in mm2: "))

    calc = RCCalculator(b, d, fck, fyk)
    capacity, neutral_axis = calc.calculate_moment_capacity(as_prov)

    print("\n" + "="*40)
    print(f"Neutral Axis Depth (x): {neutral_axis:.2f} mm")
    print(f"Moment Capacity (Mrd):  {capacity:.2f} kNm")
    print("="*40)

if __name__ == "__main__":
    main()