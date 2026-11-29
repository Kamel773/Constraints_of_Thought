import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at (0, 0, 0)
box = (
    cq.Workplane('XY')
    .box(length, width, height)
)

# Select the vertical edges (parallel to Z) for filleting
vertical_edges = box.edges('|Z')

# Apply the fillet to the vertical edges
box = vertical_edges.fillet(fillet_radius)

# Translate so the base is centered at the origin (bottom face at z = -height/2)
box = box.translate((0, 0, -height/2))

# Export as STL
box.val().exportStl('CoT.stl')