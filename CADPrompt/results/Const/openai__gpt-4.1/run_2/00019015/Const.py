import cadquery as cq

# Step 1: Create the base cylinder
cylinder_height = 0.468766
cylinder_diameter = 1.31858
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Step 2: Create the rectangular prism
top_length = 1.5
top_width = 0.1875
top_height = 0.075
prism = (
    cq.Workplane("XY")
    .rect(top_length, top_width)
    .extrude(top_height)
)

# Step 3 & 4: Position the prism horizontally and flush with the top face of the cylinder
# The prism's center is at (0, 0, top_height/2) right after creation, we need to move it so that its bottom
# face is at the cylinder's top (which is at z = cylinder_height)
prism = prism.translate((0, 0, cylinder_height + top_height/2))

# Combine the two solids
result = cylinder.union(prism)

# Export as STL
result.val().exportStl("Const.stl")