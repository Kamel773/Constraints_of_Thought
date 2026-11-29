import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

wp = cq.Workplane('XY').rect(length, width)
profile = wp.extrude(height)

profile = profile.vertices('>Y or <Y').fillet(fillet_radius)

profile.val().exportStl('MCTS_with_CoT.stl')