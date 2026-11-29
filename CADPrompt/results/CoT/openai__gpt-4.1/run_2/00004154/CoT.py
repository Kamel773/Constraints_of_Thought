import cadquery as cq

# Step 1: Create the base box
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at the origin
box = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Fillet the vertical edges (those parallel to Z)
# Select only the vertical edges
vertical_edges = box.edges('|Z')
box = vertical_edges.fillet(fillet_radius)

# Step 3: Translate so the base is centered at the origin
# The box base is at z=0, so shift by -height/2 in Z
box = box.translate((0, 0, -height/2))

# Step 4: Export as STL
box.val().exportStl("CoT.stl")