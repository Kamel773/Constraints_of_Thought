import cadquery as cq

# PARAMETERS
bulb_diameter = 0.358436
rect_length = 0.192347  # along thermometer
rect_width = 0.592709  # across thermometer (should be less than bulb diameter; it's 'thin')
rect_height = rect_width * 7  # 7 times width as per instructions
bulb_overlap = 0.02193
hole_diameter = 0.052367
hole_edge_offset = 0.048552
extrude_depth = 0.029536

# Calculate positions
bulb_radius = bulb_diameter / 2
rect_center_y = bulb_radius - bulb_overlap + rect_length / 2

# The union must create a planar face, not just multiple wires
result = (
    cq.Workplane("XY")
    .circle(bulb_radius)
    .moveTo(0, rect_center_y)
    .rect(rect_width, rect_length)
    .consolidateWires() # combine wires into single face if necessary (optional)
    .extrude(extrude_depth) # Extrude both together first to create a solid
)

# Calculate the hole center in Y
# y2 = rect_center_y + rect_length / 2
# y_hole = y2 - hole_edge_offset
x_hole = 0
y_hole = (rect_center_y + rect_length / 2) - hole_edge_offset

# NOW cut the hole: cut a cylinder from the solid at the correct position
solid = (
    result
    .faces('>Z') # select the top face
    .workplane(centerOption='CenterOfMass')
    .center(x_hole, y_hole - rect_center_y) # Because face is at (0,rect_center_y), offset by y_hole-rect_center_y
    .hole(hole_diameter)
)

# Export as STL
solid.val().exportStl("MCTS.stl")