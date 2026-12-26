# RC Section Capacity (Eurocode 2)

Command-line tool for the bending capacity `MRd` of a singly reinforced rectangular concrete section, checked against a design moment `MEd`.

## Method

Rectangular stress block, `fcd = 0.85 fck / 1.5`, `fyd = fyk / 1.15`.

| Quantity | Formula |
|---|---|
| Effective depth | `d = h − cover − Ø_stirrup − Ø_bar/2` |
| Neutral axis | `x = As·fyd / (0.8·b·fcd)` |
| Capacity | `MRd = As·fyd·(d − 0.4x)` |

The tool rejects sections where the steel would not yield, and warns about minimum and maximum reinforcement and `x/d > 0.45`.

## Run

Python 3, standard library only.

```bash
git clone https://github.com/anar-hamdullayev/section-capacity-analysis.git
cd section-capacity-analysis
python section_capacity.py
```

## Worked example

300 × 600 mm, cover 40 mm, 10 mm stirrups, C25/30, fyk = 420 MPa, MEd = 208.91 kNm (from [rc-load-calculator](https://github.com/anar-hamdullayev/rc-load-calculator)).

| Bars | MRd (kNm) | MEd / MRd | Result |
|---|---|---|---|
| 3 Ø20 | 171.9 | 1.22 | not OK |
| 4 Ø20 | 223.0 | 0.94 | OK |

## Limitations

- Bending only: no shear, anchorage, bar spacing, deflection or cracking checks.
- Single layer of tension steel, no compression steel, fck ≤ 50 MPa.
- Educational tool. Not a substitute for a checked design.
