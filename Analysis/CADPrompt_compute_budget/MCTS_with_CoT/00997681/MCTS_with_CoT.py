import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = 0.025
wp = cq.Workplane('XY')
rect = wp.rect(length, width).extrude(height)
profile = rect.edges('|Z').fillet(fillet_radius)
profile.val().exportStl("MCTS_with_CoT.stl")