import cadquery as cq

# Step 1: Create the main cylinder base
cylinder_height = 0.468766
cylinder_diameter = 1.31858
cylinder_radius = cylinder_diameter / 2
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Create the rectangular prism for the top feature
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
prism = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width, centered=True)
    .extrude(prism_height)
)

# Step 3: Position the prism horizontally on top of the cylinder, centers aligned in X and Y
# The bottom face of the prism must be at the top face of the cylinder
prism = prism.translate((0, 0, cylinder_height + prism_height / 2))

# Combine both solids
result = cylinder.union(prism)

# Export the result
result.val().exportStl("Const.stl")