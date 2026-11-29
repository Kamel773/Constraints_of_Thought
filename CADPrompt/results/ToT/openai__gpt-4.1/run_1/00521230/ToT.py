import cadquery as cq

# Cylinder dimensions
cyl_diam = 0.02262
cyl_height = 0.75

# Hole diameter
hole_diam = 0.015476

# Offsets from edges (axial positions, from bottom)
hole_offsets = [  # distances from bottom face
    0.75 - 0.004167,            # Top hole
    0.123228,                   # Bottom hole #1
    0.06399                     # Bottom hole #2 (closer to center)
]

# For the two bottom holes, let's place them 120 deg apart around the circle, but slightly closer to the center for the third
hole_radial_offset = (cyl_diam - hole_diam)/2 - 0.001  # a bit inset so hole is complete
hole_radial_offset2 = hole_radial_offset - 0.002      # slightly closer to center for the third hole

# Start with the solid cylinder
result = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)

# 1. Top hole (let's put it at X+ direction, near perimeter)
result = result.faces("<Z").workplane(offset=hole_offsets[0]).center(hole_radial_offset,0).hole(hole_diam)

# 2. Bottom holes (120 degrees apart)
import math
angle1 = 0  # X+
angle2 = 120 # 120 deg from X+

# First bottom hole (X+ direction)
x1 = hole_radial_offset * math.cos(math.radians(angle1))
y1 = hole_radial_offset * math.sin(math.radians(angle1))
result = result.faces("<Z").workplane(offset=hole_offsets[1]).center(x1, y1).hole(hole_diam)

# Second bottom hole (120 deg, slightly closer to center)
x2 = hole_radial_offset2 * math.cos(math.radians(angle2))
y2 = hole_radial_offset2 * math.sin(math.radians(angle2))
result = result.faces("<Z").workplane(offset=hole_offsets[2]).center(x2, y2).hole(hole_diam)

# Rotate and translate for proper orientation (e.g., stand upright on Y axis)
# Let's rotate 90 deg about X to stand up along Y, then move origin to bottom center
result = result.rotate((0,0,0), (1,0,0), 90)
result = result.translate((0, cyl_height/2, 0))

# Export STL
result.val().exportStl("ToT.stl")