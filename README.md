# Structural Analysis Tools (RC Elements)
This repository provides a collection of Python scripts designed to assist structural engineers in the analysis of Reinforced Concrete (RC) elements. The tools focus on automated load distribution and cross-sectional capacity checks.


# Main Features

1. Load & Moment Calculator
Slab Weight Analysis: Automatically calculates the self-weight of slabs based on thickness and concrete density.


Integrated Loading: Accounts for live loads (occupancy) and superimposed dead loads (finishes/partitions).

Load Path Automation: Transfers area loads from slabs to supporting beams using the Tributary Width method.

Analysis Results: Provides the total factored linear load and the maximum design bending moment for the beam.

2. Section Capacity Calculator
Flexural Strength: Determines the ultimate moment resistance of a given concrete section.

Smart Input: Allows users to input rebar quantity and diameter instead of manual area calculations.

Cover Management: Accounts for concrete cover to find the effective depth of the reinforcement.

Material Flexibility: Works with various concrete grades and steel yield strengths.


# How to Run

1) Clone the repository to your local machine:
   
   git clone https://github.com/anar-hamdullayev/section-capacity-analysis

2) Run the interactive scripts via terminal:
   
   python structural_calc.py
   OR
   python section_capacity.py


# Example Test Case
<img width="415" height="527" alt="image" src="https://github.com/user-attachments/assets/465e317e-32e0-46dc-ba53-b7ae6bc1d4e9" />


Section: 300mm x 600mm Beam.

Setup: 50mm concrete cover protection for rebars.

Materials: C25/30 Concrete and S420 Steel reinforcement.

Reinforcement: 3 rebars with 20mm diameter.

Output: The tool calculates the safe moment capacity that the beam can withstand before failure.


