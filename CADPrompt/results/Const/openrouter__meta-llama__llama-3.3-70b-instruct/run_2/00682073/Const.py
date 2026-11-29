from cadquery import cq

# Step 1: Create the initial rectangular block
block = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Step 2: Define the smaller rectangular cutout
cutout = cq.Workplane("XY").rect(0.25, 0.5).extrude(0.25)

# Step 3: Position the cutout in the center of the block, aligned with the top edge
cutout = cutout.translate((0.75/2 - 0.25/2, 0, 0.75 - 0.25))

# Step 4: Negatively extrude the cutout to create the 'U' shape
result = block.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")