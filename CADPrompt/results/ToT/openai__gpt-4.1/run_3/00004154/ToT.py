import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box, centered on (0,0,0)
box = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Select only the vertical edges (those parallel to Z)
vertical_edges = box.edges("|Z")

# Apply the fillet to the vertical edges
box = box.edges("|Z").fillet(fillet_radius)

# Translate so that the base is centered at Z=0
box = box.translate((0, 0, height/2))

# Export to STL
box.val().exportStl("ToT.stl")