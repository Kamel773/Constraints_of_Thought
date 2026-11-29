from cadquery import cq

# Step 1: Create a cylindrical object with specified dimensions
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.09494)

# Step 2: Define the central hole's dimensions
hole = cq.Workplane("XY").circle(0.93038 / 2).extrude(0.09494)

# Step 3: Align the hole with the cylinder's center
# This step is implicit in CadQuery as the hole and cylinder are created at the same origin

# Step 4: Create the central hole through the cylinder
result = result.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")