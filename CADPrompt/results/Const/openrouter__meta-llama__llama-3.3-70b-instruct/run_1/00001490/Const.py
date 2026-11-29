from cadquery import cq

# Step 1: Create a cylinder with specified dimensions
result = (cq.Workplane("XY").circle(0.75).extrude(0.48649))

# Step 2: Define a central circular cutout
cutout = (cq.Workplane("XY").circle(0.243243243243244 / 2).extrude(0.48649))

# Step 3 & 4: Align the cutout with the cylinder's Z-axis and perform a subtraction operation to create the cutout
result = result.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")