import cadquery as cq
# Dimensions
length = 1.5
width = 1.2
height = 0.15
center_hole_dia = 0.675
side_hole_dia = 0.1968
edge_offset = 0.033
# Build base box
result = cq.Workplane('XY').box(length, width, height)
# Central hole
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(center_hole_dia)
# Calculate Y coordinate for holes (centered vertically)
hole_y = 0
# Calculate X coordinates for side holes
half_length = length / 2
x_left = -half_length + edge_offset + side_hole_dia/2
x_right = half_length - edge_offset - side_hole_dia/2
# Drill left side hole
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([(x_left, hole_y)]).hole(side_hole_dia)
# Drill right side hole
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([(x_right, hole_y)]).hole(side_hole_dia)
# Export
result.val().exportStl("MCTS_with_CoT.stl")