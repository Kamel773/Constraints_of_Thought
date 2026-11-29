from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.5 units in width as the base of the U-shaped object.
result = cq.Workplane("XY").rect(0.75, 0.5)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the main body of the U-shaped object.
result = result.extrude(0.75)

# Step 3: Sketch a smaller rectangle with dimensions 0.25 units in length and 0.5 units in height, positioning it in the middle of the first rectangle and aligned with the top edge.
cutout = cq.Workplane("XY").rect(0.25, 0.5).translate((0.75/2 - 0.25/2, 0))

# Step 4: Negatively extrude the smaller rectangle by 0.25 units to create a cutout in the original rectangular block and form the U-shaped object.
result = result.cut(cutout.extrude(-0.25))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")