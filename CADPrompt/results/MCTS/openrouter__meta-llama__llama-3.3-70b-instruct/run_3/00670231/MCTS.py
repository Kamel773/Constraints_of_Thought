from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.9 units and a width of 1.5 units on the X-Y plane.
rect = cq.Workplane("XY").rect(0.9, 1.5)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create a 3D rectangular solid.
rectangular_solid = rect.extrude(0.75)

# Step 3: Create a circular hole with a diameter of 0.45 units in the middle of the rectangle, offset by 0.075 units from the center towards the left, by subtracting a cylinder from the rectangular solid.
cylinder = cq.Workplane("XY").move(-0.075, 0).circle(0.45/2).extrude(0.75)
result = rectangular_solid.cut(cylinder)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")