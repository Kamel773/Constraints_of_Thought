import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane('XY')
rect = wp.rect(length, width)
profile = rect.fillet(fillet_radius)
result = profile.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")