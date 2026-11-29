import cadquery as cq

rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054
hex_length = (2/3) * rect_width
hex_max_width = 0.188808

wp = cq.Workplane('XY')

# Start sketch at (0,0), draw rectangle counterclockwise
txt = [
    (0, 0),
    (rect_width, 0),
    (rect_width, rect_height),
    (0, rect_height),
    (0, 0)
]

# Semi-hexagonal section attached to the long edge (bottom, from (0,0) to (hex_length, 0))
# Sequence: (0,0) -> (hex_length,0) -> (hex_length*3/4, -hex_max_width/2) -> (hex_length/2, -hex_max_width) -> (hex_length/4, -hex_max_width/2) -> (0,0)
semi_hex = [
    (0, 0),
    (hex_length, 0),
    (hex_length*3/4, -hex_max_width/2),
    (hex_length/2, -hex_max_width),
    (hex_length/4, -hex_max_width/2),
    (0, 0)
]

# Build the combined wire
wp = wp.polyline(txt[:-1]).close()
wp = wp.polyline(semi_hex).close()

result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
