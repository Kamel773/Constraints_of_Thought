from cadquery import cq

# Step 1: Create a cylinder with specified dimensions
result = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Step 2: Shell the top face of the cylinder inward
result = result.faces(">Z").shell(-0.075)

# Step 3: Translate the cylinder to the origin
result = result.translate((0, 0, -0.3))

# Export the result as an STL file
result.val().exportStl("Const.stl")