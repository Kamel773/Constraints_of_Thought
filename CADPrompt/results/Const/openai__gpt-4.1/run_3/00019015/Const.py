import cadquery as cq

# Parameters
cyl_height = 0.468766
cyl_diameter = 1.31858
cyl_radius = cyl_diameter / 2

prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Step 1: Create the cylinder base
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, True))
)

# Step 3-5: Position the prism horizontally above the cylinder
# The center of the prism in X and Y is at (0,0), and its bottom should sit on the top of the cylinder
# The prism is centered, so its bottom Z = -prism_height/2; to sit on cylinder top (cyl_height),
# need to move the prism so its bottom Z is at cyl_height.
# So shift in Z by: cyl_height + prism_height/2
prism = prism.translate((0, 0, cyl_height + prism_height/2))

# Combine the two solids
result = cylinder.union(prism)

# Export as STL
result.val().exportStl("Const.stl")