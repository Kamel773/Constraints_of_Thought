from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.5 units in width as the base of the object.
result = cq.Workplane("XY").rect(0.75, 0.5)

# Step 2: Extrude the rectangular sketch to a height of 0.375 units to create the 3D rectangular object.
result = result.extrude(0.375)

# Step 3: Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle, aligning its flat edge with the rectangle's surface.
semicircle = cq.Workplane("XY").moveTo(0, 0.25).circle(0.26785).extrude(0.375, combine=False)

# Step 4: Negatively extrude the semi-circle sketch to create a cutout in the original rectangular object.
result = result.cut(semicircle)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")