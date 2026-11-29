import cadquery as cq
# Base prism dimensions
length = 1.5
width = 1.2
height = 0.15
# Hole diameters
large_hole_dia = 0.675
small_hole_dia = 0.1968
# Offset for small holes from left/right edge
edge_offset = 0.033
# Create base prism
result = cq.Workplane('XY').box(length, width, height)
# Cut large central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(large_hole_dia)
# Y position for small holes is centered
y_center = 0
# Z is through all
# Left small hole X position
left_x = -length/2 + edge_offset
# Right small hole X position
right_x = length/2 - edge_offset
# Cut left small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(left_x, y_center)]).hole(small_hole_dia)
# Cut right small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(right_x, y_center)]).hole(small_hole_dia)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")