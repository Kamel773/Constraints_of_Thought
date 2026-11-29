import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
center_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
wp = cq.Workplane('XY')
# Create base prism
result = wp.box(length, width, height)
# Central large hole
result = result.faces('>Z').workplane().hole(center_hole_dia)
# Calculate Y for both small holes (center line)
hole_y = 0
# Calculate X for left and right holes
left_hole_x = -length/2 + edge_offset + small_hole_dia/2
right_hole_x = length/2 - edge_offset - small_hole_dia/2
# Cut left small hole
result = result.faces('>Z').workplane().pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(small_hole_dia)
result.val().exportStl("MCTS_with_Const.stl")