from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units by 0.0075 units, centered at the origin of the coordinate system.
result = cq.Workplane("XY").rect(0.75, 0.0075).extrude(0.075)

# Since the rectangle is already centered at the origin in the sketch, no additional positioning is needed after extrusion.

# Export the result to an STL file
result.val().exportStl("MCTS.stl")