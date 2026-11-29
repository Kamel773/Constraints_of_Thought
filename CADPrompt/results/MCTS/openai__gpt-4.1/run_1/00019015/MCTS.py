import cadquery as cq

# Dimensions
cyl_height = 0.468766
cyl_diameter = 1.31858
cyl_radius = cyl_diameter / 2

prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Step 1: Create the cylinder
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
)

# Step 3: Position the prism so its center is above the cylinder and its bottom is flush with the cylinder's top
# The bottom of the prism should be at z = cyl_height, so move the prism up by (cyl_height + prism_height/2)
prism = prism.translate((0, 0, cyl_height + prism_height / 2))

# Combine the cylinder and the positioned prism
result = cylinder.union(prism)

# Export as STL
result.val().exportStl("MCTS.stl")