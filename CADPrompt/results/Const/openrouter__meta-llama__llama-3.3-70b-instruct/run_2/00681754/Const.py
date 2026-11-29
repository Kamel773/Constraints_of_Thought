from cadquery import cq

# Step 1: Create a sketch for the rectangular base plate with specified dimensions.
length = 1.09115
width = 1.5
height = 0.361568
block = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Extrude the sketch to form the rectangular block.
# Already done in Step 1

# Step 3: Create a sketch of a circle on the top face of the block for the cylinder.
circle_diameter = 0.427203
cylinder = block.faces("+Z").workplane().circle(circle_diameter / 2).extrude(0.271176)

# Step 4: Extrude the circle sketch to form the cylinder with specified height.
# Already done in Step 3

# Step 5: Combine the block and the cylinder to form the final 3D object.
result = block.union(cylinder)
result.val().exportStl("Const.stl")