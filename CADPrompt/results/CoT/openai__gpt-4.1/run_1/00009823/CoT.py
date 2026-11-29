import cadquery as cq

# Parameters
gon_sides = 6
side_length = 1.5
extrude_height = 0.016238

# Calculate the radius of the circumscribed circle
import math
radius = side_length / (2 * math.sin(math.pi / gon_sides))

# Create the hexagonal prism
result = (
    cq.Workplane("XY")
    .polygon(gon_sides, 2 * radius * math.sin(math.pi / gon_sides))
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT.stl")
