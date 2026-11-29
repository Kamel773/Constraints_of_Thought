from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units as the base of the cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.113636)

# Step 2: Extrude the sketched circle vertically by 0.113636 units to form a solid cylinder.
# Already done in step 1

# Step 3: Create a circular hole at the center of the cylinder with a diameter of 0.738636 units that extends through the entire height of the cylinder.
result = result.faces("+Z").hole(0.369318)

# Step 4: Position the circular hole at the center of the cylinder to complete the object.
# Already done in step 3, since the hole is created at the center by default

# Export the result as an STL file
result.val().exportStl("MCTS.stl")