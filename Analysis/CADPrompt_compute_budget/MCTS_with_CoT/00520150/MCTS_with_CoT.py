import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
leg_thickness = 0.25
wp = cq.Workplane('XY')
l_leg = wp.rect(leg_thickness, width, centered=False).extrude(height)
h_leg = cq.Workplane('XY').rect(length, leg_thickness, centered=False).extrude(height)
l_leg = l_leg.translate((0, 0, 0))
h_leg = h_leg.translate((0, width - leg_thickness, 0))
l_shape = l_leg.union(h_leg)
l_shape.val().exportStl("MCTS_with_CoT.stl")