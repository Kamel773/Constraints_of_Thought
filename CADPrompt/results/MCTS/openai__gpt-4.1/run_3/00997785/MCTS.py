import cadquery as cq
import math

# 1. Sketch a regular hexagon with a side length of 1.50001 units on the XY plane
side_length_hex = 1.50001
hex_radius = side_length_hex / (2 * math.sin(math.pi / 6))  # side = 2 * r * sin(pi/n), n=6

hex_sketch = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)  # polygon inscribed in a circle of diameter 2*radius
)

# 2. Extrude the hexagon upward by 0.409382 units
hex_solid = hex_sketch.extrude(0.409382)

# 3. Sketch a square with side length 0.867904 units, centered and rotated by 45 degrees, on top face
square_side = 0.867904
square_sketch = (
    hex_solid.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), 45)
)

# Extrude the square upward by 0.272921 units
result = square_sketch.extrude(0.272921)

# Export as STL
result.val().exportStl("MCTS.stl")