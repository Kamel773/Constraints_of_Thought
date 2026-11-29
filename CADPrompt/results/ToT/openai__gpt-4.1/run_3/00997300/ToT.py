import cadquery as cq
import math

# Parameters
cyl_height = 0.375
cyl_dia = 1.5
center_hole_dia = 0.1875
small_hole_dia = 0.1125
small_hole_r = 0.24375  # radial offset for small holes

# Create main cylinder
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# Cut central hole
result = result.faces("<Z").workplane().hole(center_hole_dia)

# Positions for the 3 small holes (at 120 degree intervals)
angles_deg = [0, 120, 240]
for angle in angles_deg:
    x = small_hole_r * math.cos(math.radians(angle))
    y = small_hole_r * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(small_hole_dia)

# Export to STL
result.val().exportStl("ToT.stl")