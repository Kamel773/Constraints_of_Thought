import cadquery as cq
import math

# Dimensions
cylinder_height = 0.375
cylinder_diameter = 1.5
central_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_offset = 0.24375
num_small_holes = 3

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Cut the central hole
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(central_hole_diameter, cylinder_height)
)

# Cut the three small holes
angles = [0, 120, 240]
for angle in angles:
    x = small_hole_offset * math.cos(math.radians(angle))
    y = small_hole_offset * math.sin(math.radians(angle))
    result = (
        result
        .faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(small_hole_diameter, cylinder_height)
    )

# Export the STL
result.val().exportStl("ToT.stl")