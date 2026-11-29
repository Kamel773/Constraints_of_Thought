import cadquery as cq
import math

# Step 1: Draw a regular hexagon as the base, with side length 1.50001
hex_side = 1.50001
hex_sides = 6
# CadQuery's polygon takes the diameter of the circumscribed circle
hex_base = (
    cq.Workplane('XY')
    .polygon(hex_sides, 2 * hex_side * math.sin(math.pi / hex_sides))
)

# Step 2: Extrude the hexagonal base to height 0.409382
hex_height = 0.409382
hex_solid = hex_base.extrude(hex_height)

# Step 3: Draw a smaller square, centered on the hexagon, side length 0.867904
sq_side = 0.867904
sq_sides = 4
# CadQuery's polygon uses circumscribed circle diameter; for square, that's side * sqrt(2)
sq_diameter = sq_side * math.sqrt(2)

# Step 5: Extrude the rotated square from the top face of the hexagon upward by 0.272921
sq_height = 0.272921
# Move to the top face of the hexagon, draw polygon, rotate, and extrude
square_top = (
    hex_solid
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .polygon(sq_sides, sq_diameter)
    .rotate((0, 0, 0), (0, 0, 1), 45)  # Rotate 45 deg about Z axis
    .extrude(sq_height)
)

# The final object is the union of the hex base and the extruded square
tiered_object = square_top

# Export as STL
tiered_object.val().exportStl("Const.stl")