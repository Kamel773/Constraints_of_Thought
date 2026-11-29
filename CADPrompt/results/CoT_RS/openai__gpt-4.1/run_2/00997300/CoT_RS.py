import cadquery as cq
import math

# Dimensions
cyl_height = 0.375
cyl_diam = 1.5
central_hole_diam = 0.1875
small_hole_diam = 0.1125
hole_offset = 0.24375
num_small_holes = 3

# Create main cylinder
result = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)

# Cut central hole
result = result.faces("<Z").workplane() \
    .hole(central_hole_diam, depth=cyl_height)

# Calculate positions for 3 holes in a triangle
for i in range(num_small_holes):
    angle = math.radians(i * 360 / num_small_holes)
    x = hole_offset * math.cos(angle)
    y = hole_offset * math.sin(angle)
    result = result.faces("<Z").workplane() \
        .center(x, y) \
        .hole(small_hole_diam, depth=cyl_height)

# Export as STL
result.val().exportStl("CoT_RS.stl")
