import cadquery as cq

length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

box = cq.Workplane("XY").box(length, width, height)
# Select all vertical edges (edges parallel to Z)
filleted_box = box.edges("|Z").fillet(fillet_radius)
# Move so base is centered at the origin (translate +z by height/2)
result = filleted_box.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")