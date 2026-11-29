import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# 1. Create the box (centered at origin)
box = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# 2. Apply fillet to all four vertical edges
# Vertical edges are parallel to Z, so select edges where the direction is (0,0,1)
box = box.edges('|Z').fillet(fillet_radius)

# 3. Translate so that base is centered at the origin (box is already centered at XY, base at Z=0)
# No further translation needed since base is at Z=0 and centered at (0,0)

# Export to STL
box.val().exportStl("MCTS.stl")