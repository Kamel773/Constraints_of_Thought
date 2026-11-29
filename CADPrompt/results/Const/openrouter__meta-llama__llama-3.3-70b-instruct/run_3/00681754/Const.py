from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.09115
width = 1.5
height = 0.361568
rectangle = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangular base plate to form the block.
block = rectangle.extrude(height)

# Step 3: Create a circular sketch centered on the top face of the block.
diameter = 0.427203
circle = cq.Workplane("XY").circle(diameter/2)

# Step 4: Extrude the circular sketch upwards to form the cylinder.
cylinder_height = 0.271176
cylinder = circle.extrude(cylinder_height)

# Combine the block and cylinder.
result = block.union(cylinder)

# Export the result as an STL file.
result.val().exportStl("Const.stl")