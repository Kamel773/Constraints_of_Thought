import cadquery as cq
import math

# Step 1: Sketch a regular hexagon with a side length of 1.50001 units on the base plane
side_length_hex = 1.50001
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * side_length_hex * math.sin(math.pi/6) / math.sin(math.pi/3))
)
# ---
# Step 2: Extrude the hexagon upwards to a height of 0.409382 units
hex_height = 0.409382
hex_solid = hexagon.extrude(hex_height)
# ---
# Step 3: Sketch a square with side lengths of 0.867904 units, centered on the top face, rotated by 45 degrees
square_side = 0.867904
square_offset = 0.0  # Centered
square_height = 0.272921
angle = 45  # degrees

# Select the top face of the hexagonal base
top_face = hex_solid.faces("+Z").workplane(centerOption="CenterOfBoundBox")

# Draw and rotate the square, then extrude
final = (
    top_face
    .center(square_offset, square_offset)
    .rect(square_side, square_side, forConstruction=False)
    .rotate((0, 0, 0), (0, 0, 1), angle)
    .extrude(square_height)
)

# Export as STL
final.val().exportStl("MCTS.stl")