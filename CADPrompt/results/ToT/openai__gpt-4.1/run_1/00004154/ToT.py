import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at the origin
box = cq.Workplane("XY").box(length, width, height)

# Select vertical edges for filleting (parallel to Z axis)
vertical_edges = box.edges('|Z')

# Apply fillet to vertical edges
box = box.edges('|Z').fillet(fillet_radius)

# Move the box so its base is centered at the origin (bottom face at z=0)
box = box.translate((0, 0, height / 2))

# Export as STL
box.val().exportStl("ToT.stl")