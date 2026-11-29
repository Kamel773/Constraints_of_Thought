import cadquery as cq
import math

# Parameters
side_length = 1.5  # length of each side
num_sides = 6
extrude_height = 0.016238

# Calculate the distance from center to vertex (radius)
# For a regular polygon: radius = side_length / (2 * sin(pi / n))
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism
result = (
    cq.Workplane("XY")
      .polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides))
      .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")