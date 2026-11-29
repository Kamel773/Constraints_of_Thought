from cadquery import cq

# Create a 3D box
box = cq.Workplane("XY").rect(0.70588, 0.40809).extrude(0.22059)

# Apply fillet to the vertical edges
box = box.edges("Z").fillet(0.08)

# Translate the box so its base is centered at the origin
box = box.translate((-(0.70588/2), -(0.40809/2), 0))

# Save the output as an STL file
box.val().exportStl("CoT.stl")