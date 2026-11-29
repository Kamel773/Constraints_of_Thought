import cadquery as cq
import math
# Step 1: Draw a regular hexagon with side length 1.50001
hex_side = 1.50001
hex_height = 0.409382
# Calculate the radius (distance from center to vertex) for a regular hexagon
theta = math.pi / 6
hex_radius = hex_side / (2 * math.sin(math.pi / 6))
# Create the hexagon and extrude
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)
    .extrude(hex_height)
)
# Step 2: Draw a smaller square, center it, rotate 45 degrees, and extrude on top
square_side = 0.867904
square_height = 0.272921
# Calculate diagonal to ensure center placement
# The square is rotated 45 deg, so use transform
square = (
    cq.Workplane("XY")
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(square_height)
)
# Step 3: Combine both solids into one
result = hexagon.union(square)
result.val().exportStl("MCTS_with_Const.stl")