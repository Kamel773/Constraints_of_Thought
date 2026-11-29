import cadquery as cq
import math

# Step 1: Draw a regular hexagon with side length 1.50001 units
side_length = 1.50001
hex_radius = side_length / (2 * math.sin(math.pi / 6))  # side = 2 * r * sin(pi/6)
hexagon = cq.Workplane('XY').polygon(6, 2 * hex_radius)

# Step 2: Extrude the hexagonal base sketch to a height of 0.409382 units
hex_extrude_height = 0.409382
hex_solid = hexagon.extrude(hex_extrude_height)

# Step 3: Draw a square with side 0.867904 units, centered on the top face, rotated by 45 degrees
square_side = 0.867904
square = (
    hex_solid
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(square_side, square_side, forConstruction=False)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(0.272921)
)

# Export the final solid
square.val().exportStl("MCTS_with_CoT.stl")