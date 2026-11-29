import cadquery as cq

# Step 1: Define parameters
length = 1.0
width = 0.75
height = 0.75
cyl_diameter = 0.5
cyl_height = height

# Step 2: Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Create the cylinder for the hole, centered on the top face
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter / 2)
    .extrude(height)
)

# Step 4: Subtract the cylinder from the prism
result = prism.cut(cylinder)

# Export the resulting solid
result.val().exportStl("Const.stl")