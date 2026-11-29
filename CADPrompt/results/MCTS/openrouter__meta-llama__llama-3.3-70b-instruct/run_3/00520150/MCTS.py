from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units by 0.75 units to form the base of the L-shaped object.
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the sketch to a height of 0.1875 units to create the three-dimensional object.
result = result.extrude(0.1875)

# Step 3: Cut out a rectangular section from the object to create the L-shape, with one side being 0.75 units and the other being a fraction of 0.75 units to form the shorter leg of the L.
result = result.cut(cq.Workplane("XY").rect(0.75, 0.25).translate((0, 0.25, 0)).extrude(0.1875))

# Step 4: Position the L-shaped object in a standard orientation to finalize its construction.
# No additional code is needed for this step as the object is already in the standard orientation.

# Export the result as an STL file
result.val().exportStl("MCTS.stl")