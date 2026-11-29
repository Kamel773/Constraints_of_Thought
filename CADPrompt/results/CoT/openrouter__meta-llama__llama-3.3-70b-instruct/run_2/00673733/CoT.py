from cadquery import cq

# Create the first cylinder
radius = 0.249945 / 2
height = 0.75
cylinder1 = cq.Workplane("XY").cylinder(radius, height)

# Create the second cylinder translated along the Z-axis
import numpy as np
z_translation = 0.125404
diameter = 0.249945
radius = diameter / 2
cylinder2 = (cq.Workplane("XY")
             .cylinder(radius, height)
             .translate((0, 0, z_translation)))

# Subtract the second cylinder from the first to form a crescent shape
crescent = cylinder1 - cylinder2

# Translate the resulting shape by half the width in the negative Y direction to center it
crescent_centered = crescent.translate((0, -height / 2, 0))

# Save the resulting shape to an STL file
crescent_centered.val().exportStl("CoT.stl")