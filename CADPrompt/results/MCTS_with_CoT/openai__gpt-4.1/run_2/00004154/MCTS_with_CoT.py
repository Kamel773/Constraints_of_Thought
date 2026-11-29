import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
# Step 1: Create the box
box = cq.Workplane('XY').box(length, width, height)
# Step 2: Fillet the four vertical edges
# Select vertical edges: those parallel to Z axis
vertical_edges = box.edges('|Z')
box = vertical_edges.fillet(fillet_radius)
# Step 3: Translate so that the base is centered at the origin
# Move by -height/2 in Z so that the bottom face lies on Z=0
box = box.translate((0, 0, -height / 2))
box.val().exportStl("MCTS_with_CoT.stl")