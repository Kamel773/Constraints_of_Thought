import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at the origin
box = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Select the vertical edges (parallel to Z axis)
vertical_edges = box.edges('|Z')

# Apply fillet to vertical edges
box = vertical_edges.fillet(fillet_radius)

# The box base is already centered at the origin due to centered=(True, True, False)
# Export to STL
box.val().exportStl("CoT_RS.stl")
