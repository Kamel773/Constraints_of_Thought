import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
box = cq.Workplane('XY').box(length, width, height)
# Select only vertical edges (parallel to Z) at the four vertical sides
box = box.edges('|Z').fillet(fillet_radius)
# Move so base is centered at origin (i.e., z from 0 to height/2 to -height/2 to height/2)
box = box.translate((0, 0, height/2))
result = box
result.val().exportStl("MCTS_with_Const.stl")