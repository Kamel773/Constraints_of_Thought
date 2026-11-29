from cadquery import cq

# Create a 3D box
box = cq.Workplane("XY").rect(0.70588, 0.40809).extrude(0.22059)

# Fillet the vertical edges of the box
box = box.fillet(0.08)

# Translate the box so that its base is centered at the origin
box = box.translate((-(0.70588/2), -(0.40809/2), 0))

# Save the box as an STL file
result = box.val().exportStl("CoT_RS.stl")