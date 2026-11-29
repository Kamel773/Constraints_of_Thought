import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038
wp = cq.Workplane('XY').rect(length, width, forConstruction=False).extrude(height)
wp = wp.edges('|Z').fillet(corner_radius)
wp.val().exportStl('MCTS_with_CoT.stl')