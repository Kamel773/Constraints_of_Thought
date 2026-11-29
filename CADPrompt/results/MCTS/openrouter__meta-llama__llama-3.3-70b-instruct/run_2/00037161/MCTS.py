from cadquery import cq

# Step 1: Sketch a square with dimensions 1.5 units in length and width on the X-Y plane.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the sketched square to a height of 0.0255 units to create the base shape.
result = result.extrude(0.0255)

# Step 3: Cut a rectangle with dimensions 0.12 units in length and 0.24 units in width from the center of the extruded square, maintaining the same height as the square.
result = result.faces("+Z").workplane().rect(0.12, 0.24).cutThruAll()

# Save the output as an STL file
result.val().exportStl("MCTS.stl")