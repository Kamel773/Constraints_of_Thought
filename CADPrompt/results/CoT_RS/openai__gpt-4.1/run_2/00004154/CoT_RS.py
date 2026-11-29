import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at (0, 0, height/2)
box = (
    cq.Workplane('XY')
    .box(length, width, height)
)

# Select vertical edges for filleting (edges parallel to Z)
vertical_edges = box.edges('|Z')

# Apply fillet to vertical edges
box = vertical_edges.fillet(fillet_radius)

# Translate the box so that its base is centered at the origin (z = 0)
box = box.translate((0, 0, -height/2))

# Export as STL
box.val().exportStl("CoT_RS.stl")
