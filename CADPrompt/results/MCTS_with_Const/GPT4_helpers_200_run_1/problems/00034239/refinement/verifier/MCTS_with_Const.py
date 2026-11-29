import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
center_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
wp = cq.Workplane('XY')
# Create base prism centered at (0,0,0)
result = wp.box(length, width, height)
# Central large hole: must go all the way through the part
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(center_hole_dia, depth=height+0.01)
# Calculate Y for both small holes (center line)
hole_y = 0
# Calculate X for left and right holes
left_hole_x = -length/2 + edge_offset + small_hole_dia/2
right_hole_x = length/2 - edge_offset - small_hole_dia/2
# Drill both small holes all the way through
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(small_hole_dia, depth=height+0.01)
result.val().exportStl("MCTS_with_Const.stl")
