import cadquery as cq
import math

# Dimensions
cylinder_diameter = 1.5
cylinder_height = 0.375
central_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_offset = 0.24375
num_small_holes = 3

# Create the main cylinder
result = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)

# Central hole
result = result.faces("<Z").workplane().hole(central_hole_diameter)

# Triangular arrangement for small holes
angles = [0, 120, 240]  # degrees
for angle in angles:
    x = small_hole_offset * math.cos(math.radians(angle))
    y = small_hole_offset * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(small_hole_diameter)

# Export to STL
result.val().exportStl("CoT.stl")
