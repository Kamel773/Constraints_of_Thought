import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038
epsilon = 0.001
corner_radius = fillet_radius + epsilon
wp = cq.Workplane('XY').rect(length, width, forConstruction=False).extrude(height)
wp = wp.edges('not |Z').fillet(corner_radius)
vertical_edges = wp.edges('|Z')
result = vertical_edges.fillet(fillet_radius)
bbox = wp.val().BoundingBox()
wp.val().exportStl('MCTS_with_Const.stl')