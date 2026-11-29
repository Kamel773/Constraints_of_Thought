import cadquery as cq
from cadquery import Workplane

# Create a sketch of a rectangle with dimensions 0.399631 units in width and 0.091591 units in height
rect = Workplane("XY").rect(0.399631, 0.091591)

# Attach a semi-hexagonal section to the longer edge of the rectangle
hex_width = 0.188808
hex_length = (2/3) * 0.399631
hex_points = [
    (0, 0),
    (hex_width/2, hex_length/4),
    (hex_width, hex_length/2),
    (hex_width/2, 3*hex_length/4),
    (0, hex_length)
]
semi_hex = Workplane("XY").polyline(hex_points).close().extrude(0.133054)

# Combine the rectangle and semi-hexagonal section
combined = rect.extrude(0.133054).union(semi_hex)

# Extrude the combined sketch of the rectangle and semi-hexagonal section by 0.133054 units to form the 3D object
result = combined

# Export the final solid using.val().exportStl("MCTS_with_Const.stl")
result.val().exportStl("MCTS_with_Const.stl")