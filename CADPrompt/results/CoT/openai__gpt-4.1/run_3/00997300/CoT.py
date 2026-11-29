import cadquery as cq
import math

# Dimensions
cylinder_diameter = 1.5
cylinder_height = 0.375
central_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_radius = 0.24375

# Create main cylinder
result = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)

# Cut central hole
result = result.faces("<Z").workplane().hole(central_hole_diameter)

# Calculate positions of the three small holes (120 degrees apart)
angles = [0, 120, 240]
for angle in angles:
    rad = math.radians(angle)
    x = small_hole_radius * math.cos(rad)
    y = small_hole_radius * math.sin(rad)
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(small_hole_diameter)

# Export as STL
result.val().exportStl("CoT.stl")
