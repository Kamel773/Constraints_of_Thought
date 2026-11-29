import cadquery as cq

# Step 1: Define dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Step 1: Create the box with the bottom at Z=0
box = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Fillet the four vertical edges
# Select edges parallel to Z axis directly via string selector
box = box.edges("|Z").fillet(fillet_radius)

# Step 3: No translation needed; base is already correct

# Export to STL
box.val().exportStl("Const.stl")