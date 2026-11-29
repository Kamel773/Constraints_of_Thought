import cadquery as cq
import math

# Step 1: Draw a regular hexagon as the base with side length 1.50001
side_length_hex = 1.50001
num_sides_hex = 6
# For a regular polygon: radius = side / (2 * sin(pi/n))
hex_radius = side_length_hex / (2 * math.sin(math.pi / num_sides_hex))
hexagon = (
    cq.Workplane("XY")
    .polygon(num_sides_hex, hex_radius)
)

# Step 2: Extrude the hexagon to a height of 0.409382
hex_extrude_height = 0.409382
hexagon_extruded = hexagon.extrude(hex_extrude_height)

# Step 3: On top face, draw a square of side 0.867904, centered
square_side = 0.867904
square = (
    hexagon_extruded
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(square_side, square_side, forConstruction=False)
)

# Step 4: Rotate the square by 45 degrees about Z axis at center
square_rotated = square.rotate((0, 0, 0), (0, 0, 1), 45)

# Step 5: Extrude the rotated square upwards by 0.272921
square_extrude_height = 0.272921
final_model = square_rotated.extrude(square_extrude_height)

# Export as STL
final_model.val().exportStl("Const.stl")