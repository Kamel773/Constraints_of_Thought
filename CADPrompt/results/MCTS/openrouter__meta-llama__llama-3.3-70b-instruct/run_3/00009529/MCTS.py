from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of 0.55102 units as the base shape.
rect = cq.Workplane("XY").rect(1.5, 0.55102)

# Step 2: Extrude the base sketch to the specified thickness of 0.08347 units to create the initial 3D rectangle.
rect = rect.extrude(0.08347)

# Step 3: Create two extruded squares
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)
square_left = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551)

# Step 4: Position the two extruded squares on the left and right edges of the rectangle
assembly = rect.union(square_right.translate((0.75 - 0.438776/2, 0, 0.08347)))
assembly = assembly.union(square_left.translate((-0.75 + 0.331633/2, 0, 0.08347)))

# Export the result as an STL file
assembly.val().exportStl("MCTS.stl")