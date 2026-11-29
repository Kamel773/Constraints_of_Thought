import cadquery as cq

# Step 1: Draw a regular hexagon with a side length of 1.50001 units
hex_side = 1.50001
hexagon = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex_side * (3 ** 0.5) / 3)
)

# Step 2: Extrude the hexagon sketch upward by 0.409382 units
hex_solid = hexagon.extrude(0.409382)

# Step 3: Draw a square with side length 0.867904, centered and rotated by 45 degrees
square_side = 0.867904
square = (
    cq.Workplane('XY')
    .workplane(offset=0.409382)
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(0.272921)
)

# Combine the two solids
tiered_object = hex_solid.union(square)

tiered_object.val().exportStl("MCTS_with_CoT.stl")