from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of 0.55102 units as the base shape for extrusion.
rect = cq.Workplane("XY").rect(1.5, 0.55102)

# Step 2: Extrude the sketched rectangle to a height of 0.08347 units to create the base shape.
base_shape = rect.extrude(0.08347)

# Step 3: Sketch and extrude two squares, one on the left and one on the right side of the rectangle, with specified dimensions and extrusion heights.
right_square = cq.Workplane("XY").transformed(offset=(0.75, 0)).rect(0.438776, 0.438776).extrude(0.280162)
left_square = cq.Workplane("XY").transformed(offset=(-0.75, 0)).rect(0.331633, 0.331633).extrude(0.127551)

# Step 4: Align and position the two extruded squares to the left and right edges of the rectangle, ensuring proper connection and size ratio between the squares.
result = base_shape.union(right_square).union(left_square)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")