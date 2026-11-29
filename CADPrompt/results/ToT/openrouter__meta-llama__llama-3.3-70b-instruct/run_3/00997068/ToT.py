from cadquery import Assembly
from cadquery import Color
import cadquery as cq

# Create a new assembly
assy = Assembly()

# Create the base rectangle
base_rect = (cq.Workplane("XY")
              .rect(0.74801, 0.00875)
              .extrude(0.03125)
              )

# Create a small rectangular cutout
small_rect = (cq.Workplane("XY")
               .rect(0.1625, 0.0125)
               .translate((0.01875 + 0.1625/2 - 0.74801/2, 0.00875/2 - 0.0125/2, 0))
               )

# Subtract the small rectangle from the base rectangle
result = base_rect.cut(small_rect.extrude(0.03125))

# Export the result as an STL file
result.val().exportStl("ToT.stl")