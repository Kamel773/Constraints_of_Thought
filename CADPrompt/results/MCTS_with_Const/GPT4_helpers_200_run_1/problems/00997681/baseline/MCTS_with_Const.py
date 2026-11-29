import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
# Set fillet_radius to a safe, positive value less than half of the smallest feature
fillet_radius = min(length, width, height) * 0.3
wp = cq.Workplane('XY').rect(length, width).extrude(height)
wp = wp.edges('|Z').fillet(fillet_radius)
result = wp
result.val().exportStl("MCTS_with_Const.stl")