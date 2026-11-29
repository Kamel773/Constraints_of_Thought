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

# Select vertical edges (parallel to Z axis) and fillet them
box = (
    box.edges('|Z').fillet(fillet_radius)
)

# Export the result as STL file
box.val().exportStl("CoT.stl")
