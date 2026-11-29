import cadquery as cq

# Step 1: Create the box centered at the origin in the XY plane
length = 0.70588
width = 0.40809
height = 0.22059
box = cq.Workplane('XY').box(length, width, height)

# Step 2: Apply a fillet with a radius of 0.08 units to all vertical edges
vertical_edges = box.edges('|Z')
box_fillet = vertical_edges.fillet(0.08)

# Step 3: Translate the filleted box so that its base is centered at the origin in the XY plane
translated = box_fillet.translate((0, 0, height / 2))

translated.val().exportStl("MCTS_with_CoT.stl")