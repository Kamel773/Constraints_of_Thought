from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.42 units and a width of 0.75 units.
rect = cq.Workplane("XY").rect(0.42, 0.75)

# Step 2: Extrude the sketched rectangle by 0.015 units to create a 3D rectangular solid.
extuded_rect = rect.extrude(0.015)

# Step 3: Position the extruded rectangular solid at the desired coordinates in the 3D space.
# For this example, we will position it at the origin (0, 0, 0).
positioned_rect = extuded_rect

# Export the final result as an STL file.
result = positioned_rect.val().exportStl("MCTS.stl")