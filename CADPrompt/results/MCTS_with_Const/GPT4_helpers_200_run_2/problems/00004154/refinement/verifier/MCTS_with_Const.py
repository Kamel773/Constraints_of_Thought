import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
# Create box with base centered at origin (so base at Z=0, not centered at Z=0)
box = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))
# Select only the vertical edges for filleting: vertical means parallel to Z axis
box = box.edges('|Z').fillet(fillet_radius)
result = box
result.val().exportStl("MCTS_with_Const.stl")
