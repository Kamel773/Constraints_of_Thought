import cadquery as cq
import math

# Parameters
num_sides = 6
side_length = 1.5
height = 0.016238

# Calculate the radius (distance from center to vertex) for a regular hexagon
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism, base on the XY plane
result = (
    cq.Workplane("XY")
    .polygon(num_sides, radius)
    .extrude(height)
)

# Export the model to STL
result.val().exportStl("MCTS.stl")