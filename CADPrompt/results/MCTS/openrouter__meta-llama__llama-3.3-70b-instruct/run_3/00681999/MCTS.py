from cadquery import cq

# Step 1: Sketch a large rectangle with a height of 0.5 units and a width of 0.75 units as the base shape.
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.01)

# Step 2: Create a square cutout that is 0.25 units on each side and position it so that its top edge aligns with the center of the top edge of the rectangle.
square_cutout = cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2)).extrude(0.01)

# Step 3: Cut out the positioned square from the large rectangle to create the final 2D shape before extrusion.
result = result.cut(square_cutout)

# Step 4: Extrude the resulting 2D shape to a depth of 0.25 units to form the final 3D object.
result = result.extrude(0.25)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")