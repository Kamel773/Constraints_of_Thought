import cadquery as cq
import math

# Step 1: Sketch a regular hexagon with each side measuring 1.5 units.
side_length = 1.5
num_sides = 6
height = 0.016238
radius = side_length  # For hexagon, circumscribed radius = side length

# Create hexagonal prism
result = (
    cq.Workplane("XY")
    .polygon(num_sides, radius)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")